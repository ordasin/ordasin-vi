using System;
using System.Collections.Generic;
using System.IO;
using System.IO.Compression;
using System.Text;

// Busca el mod que falla: enciende la mitad de los sospechosos, el usuario juega y dice si ha fallado, y asi va descartando.
// Se guarda en busca-<juego>.txt, para poder seguir otro dia: originales, sospechosos, encendidos de la prueba y "numero;fallos;jugada".
class Busqueda { public List<string> Orig, Cand, Prueba; public int N = 1, Fallos; public bool Jugada; public enum Fin { Sigue, Es, NoEsUno, NoFalla }
    public static Busqueda Empieza(List<string> on) { var b = new Busqueda { Orig = new List<string>(on), Cand = new List<string>(on) }; b.Mitad(); return b; }
    void Mitad() { Prueba = Cand.GetRange(0, (Cand.Count + 1) / 2); }
    // Al llegar a uno solo se comprueba: si siempre fallaba, se juega sin el; si no ha fallado nunca, se juega con todos.
    public Fin Responde(bool fallo) { if (fallo) Fallos++;
        if (Cand.Count == 1) { if (Prueba.Count == 0) return fallo ? Fin.NoEsUno : Fin.Es; return fallo ? Fin.Es : Fin.NoFalla; }
        if (fallo) Cand = Prueba; else Cand = Cand.FindAll(x => !Prueba.Contains(x));
        N++; Jugada = false;
        if (Cand.Count > 1) Mitad(); else if (fallo) Prueba = new List<string>(); else if (Fallos > 0) return Fin.Es; else Prueba = new List<string>(Cand); return Fin.Sigue; }
    static bool Hay(List<string> l, string id) { return l.Exists(x => x.Equals(id, StringComparison.OrdinalIgnoreCase)); }
    // true o false: como tiene que estar en esta prueba. null: no es de los de la busqueda y no se toca
    public bool? Va(string id) { if (Hay(Cand, id)) return Hay(Prueba, id); if (Hay(Orig, id)) return true; return null; }
    public static int Cuantas(int n) { int k = 0; for (int x = 1; x < n; x *= 2) k++; return k; }
    public string[] Lineas() { Func<List<string>, string> j = l => string.Join("|", l.ToArray()); return new[] { j(Orig), j(Cand), j(Prueba), N + ";" + Fallos + ";" + (Jugada ? 1 : 0) }; }
    public static Busqueda DeLineas(string[] l) { int n, f; if (l.Length < 4) return null; var c = l[3].Split(';'); if (c.Length != 3 || !int.TryParse(c[0], out n) || !int.TryParse(c[1], out f)) return null; Func<string, List<string>> p = s => new List<string>(s.Split(new[] { '|' }, StringSplitOptions.RemoveEmptyEntries)); var b = new Busqueda { Orig = p(l[0]), Cand = p(l[1]), Prueba = p(l[2]), N = n, Fallos = f, Jugada = c[2] == "1" }; return b.Cand.Count == 0 ? null : b; } }

// Instala un mod en la carpeta de mods desde un .asi, un .dll, un .zip o una carpeta. Lo que hubiera se guarda aparte, no se borra.
class Instalador {
    public class Pega : Exception { public Pega(string m) : base(m) { } }
    class Fuente { public string Rel; public long Largo; public Func<Stream> Abre; }
    public List<string> Puestos = new List<string>(); public bool Guardado;
    readonly string mods, viejos, tmp; readonly Func<string, bool> esMod; const string Apagado = ".apagado";
    const int MaxArchivos = 5000; const long MaxBytes = 4L << 30;
    // No se instalan programas ni scripts: un mod no los necesita
    static readonly HashSet<string> No = new HashSet<string>(StringComparer.OrdinalIgnoreCase) { ".exe", ".com", ".scr", ".pif", ".msi", ".bat", ".cmd", ".ps1", ".vbs", ".vbe", ".js", ".jse", ".wsf", ".hta", ".lnk", ".url", ".reg", ".cpl", ".pdb" };
    // Los ajustes que ya tenga el usuario se respetan
    static readonly HashSet<string> Ajustes = new HashSet<string>(StringComparer.OrdinalIgnoreCase) { ".ini", ".cfg", ".json", ".toml", ".xml", ".txt", ".yml", ".yaml" };
    public Instalador(string mods, string viejos, string tmp, Func<string, bool> esMod) { this.mods = mods; this.viejos = viejos; this.tmp = tmp; this.esMod = esMod; }
    static bool Asi(string f) { return f.EndsWith(".asi", StringComparison.OrdinalIgnoreCase); }

    public void Pon(string ruta) { string ext = Path.GetExtension(ruta).ToLowerInvariant();
        if (Directory.Exists(ruta)) { var l = new List<Fuente>(); string b = ruta.TrimEnd('\\') + "\\"; if (mods.TrimEnd('\\').Equals(ruta.TrimEnd('\\'), StringComparison.OrdinalIgnoreCase)) throw new Pega("Esa ya es la carpeta de mods."); try { foreach (string f in Directory.EnumerateFiles(ruta, "*", SearchOption.AllDirectories)) { if (l.Count >= MaxArchivos) throw new Pega("Tiene demasiados archivos para ser un mod."); string q = f; l.Add(new Fuente { Rel = f.Substring(b.Length), Largo = new FileInfo(f).Length, Abre = () => File.OpenRead(q) }); } } catch (UnauthorizedAccessException) { throw new Pega("Windows no me deja leer esa carpeta."); } Paquete(l); return; }
        if (ext == ".zip") { try { using (var z = new ZipArchive(File.OpenRead(ruta), ZipArchiveMode.Read)) { if (z.Entries.Count > MaxArchivos) throw new Pega("Tiene demasiados archivos para ser un mod."); var l = new List<Fuente>(); foreach (var e in z.Entries) { var q = e; if (e.FullName.EndsWith("/") || e.FullName.EndsWith("\\")) continue; l.Add(new Fuente { Rel = e.FullName.Replace('/', '\\'), Largo = e.Length, Abre = () => q.Open() }); } Paquete(l); } } catch (InvalidDataException) { throw new Pega("Ese .zip está roto o tiene contraseña. Descárgalo otra vez."); } return; }
        if (ext == ".rar" || ext == ".7z") throw new Pega("No sé abrir .rar ni .7z. Descomprímelo y suelta aquí la carpeta.");
        string n = Path.GetFileName(ruta); if (!esMod(n)) throw new Pega("Eso no es un mod. Vale un .asi, un .zip o una carpeta.");
        if (Path.GetDirectoryName(ruta).TrimEnd('\\').Equals(mods.TrimEnd('\\'), StringComparison.OrdinalIgnoreCase)) throw new Pega("Ese mod ya está en la carpeta de mods.");
        Copia(new List<Fuente> { new Fuente { Rel = n, Largo = new FileInfo(ruta).Length, Abre = () => File.OpenRead(ruta) } }); }

    // La carpeta donde este el .asi es la que va a mods, con todo lo que tenga al lado
    void Paquete(List<Fuente> todo) { string raiz = null; int nivel = int.MaxValue; bool varias = false;
        foreach (var f in todo) { if (!Segura(f.Rel)) throw new Pega("Ese archivo intenta escribir fuera de la carpeta de mods. No lo instalo."); if (!Asi(f.Rel) || f.Rel.StartsWith("__MACOSX", StringComparison.OrdinalIgnoreCase)) continue; string d = Path.GetDirectoryName(f.Rel) ?? ""; int k = d == "" ? 0 : d.Split('\\').Length; if (k < nivel) { nivel = k; raiz = d; varias = false; } else if (k == nivel && !d.Equals(raiz, StringComparison.OrdinalIgnoreCase)) varias = true; }
        if (raiz == null) throw new Pega("No lleva ningún mod .asi dentro."); if (varias) throw new Pega("Trae varias versiones. Descomprímelo y suelta aquí solo la que quieras.");
        var l = new List<Fuente>(); string pre = raiz == "" ? "" : raiz + "\\";
        foreach (var f in todo) { if (!f.Rel.StartsWith(pre, StringComparison.OrdinalIgnoreCase) || f.Rel.StartsWith("__MACOSX", StringComparison.OrdinalIgnoreCase) || No.Contains(Path.GetExtension(f.Rel))) continue; string r = f.Rel.Substring(pre.Length), n = Path.GetFileName(r);
            if (n.EndsWith(".dll", StringComparison.OrdinalIgnoreCase) && !esMod(n) && (!n.Equals("ViceHook.dll", StringComparison.OrdinalIgnoreCase) || File.Exists(Path.Combine(mods, r)))) continue; // ViceHook: solo si falta
            if (r.IndexOf('\\') < 0 && System.Text.RegularExpressions.Regex.IsMatch(n, @"^(readme|leeme|léeme|license|licence|licencia|changelog|install|credits)\b", System.Text.RegularExpressions.RegexOptions.IgnoreCase)) continue;
            l.Add(new Fuente { Rel = r, Largo = f.Largo, Abre = f.Abre }); }
        Copia(l); }
    static bool Segura(string r) { if (r.Length == 0 || r.IndexOfAny(Path.GetInvalidPathChars()) >= 0 || r.IndexOf(':') >= 0 || r[0] == '\\' || Path.IsPathRooted(r)) return false; foreach (string p in r.Split('\\')) if (p.Trim() == "" || p.Trim(' ', '.') == "" || p.EndsWith(" ") || p.EndsWith(".")) return false; return true; }

    // Primero todo a una carpeta aparte y despues a mods: si algo falla a medias, se deja como estaba
    void Copia(List<Fuente> l) { long tot = 0; foreach (var f in l) tot += f.Largo; if (tot > MaxBytes) throw new Pega("Es demasiado grande para ser un mod."); string dv = Path.Combine(viejos, DateTime.Now.ToString("yyyy-MM-dd HH.mm.ss")); int nv = 1; while (Directory.Exists(dv)) dv = Path.Combine(viejos, DateTime.Now.ToString("yyyy-MM-dd HH.mm.ss") + " " + ++nv);
        var hechos = new List<KeyValuePair<string, string>>(); // destino -> copia de lo que habia, o null
        if (Directory.Exists(tmp)) Directory.Delete(tmp, true);
        try { var van = new List<string>();
            foreach (var f in l) { string a = Path.Combine(tmp, f.Rel), de = Path.Combine(mods, f.Rel); if (File.Exists(de) && Ajustes.Contains(Path.GetExtension(de))) continue; Directory.CreateDirectory(Path.GetDirectoryName(a)); using (var s = f.Abre()) using (var o = File.Create(a)) { var b = new byte[81920]; long q = 0; int n; while ((n = s.Read(b, 0, b.Length)) > 0) { q += n; if (q > f.Largo) throw new Pega("Ese .zip está roto o tiene contraseña. Descárgalo otra vez."); o.Write(b, 0, n); } } van.Add(f.Rel); }
            foreach (string r in van) { string de = Path.Combine(mods, r); Directory.CreateDirectory(Path.GetDirectoryName(de));
                if (esMod(r) && File.Exists(de + Apagado)) { string c = Aparte(dv, r + Apagado, de + Apagado); hechos.Add(new KeyValuePair<string, string>(de + Apagado, c)); File.Delete(de + Apagado); }
                string viejo = File.Exists(de) ? Aparte(dv, r, de) : null; hechos.Add(new KeyValuePair<string, string>(de, viejo)); File.Copy(Path.Combine(tmp, r), de, true); }
            foreach (string r in van) if (r.IndexOf('\\') < 0 && esMod(r)) Puestos.Add(r); if (hechos.Exists(h => h.Value != null && esMod(Path.GetFileName(h.Key.EndsWith(Apagado) ? h.Key.Substring(0, h.Key.Length - Apagado.Length) : h.Key)))) Guardado = true; }
        catch (Exception) { for (int i = hechos.Count - 1; i >= 0; i--) try { if (hechos[i].Value == null) File.Delete(hechos[i].Key); else File.Copy(hechos[i].Value, hechos[i].Key, true); } catch (IOException) { } catch (UnauthorizedAccessException) { } throw; }
        finally { try { if (Directory.Exists(tmp)) Directory.Delete(tmp, true); } catch (IOException) { } catch (UnauthorizedAccessException) { } } }
    static string Aparte(string dv, string r, string de) { string c = Path.Combine(dv, r); Directory.CreateDirectory(Path.GetDirectoryName(c)); File.Copy(de, c, true); return c; }
}
