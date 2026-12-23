// Mandos de PlayStation (DualSense, DualSense Edge y DualShock 4) por cable o Bluetooth. Se lee lo que manda el mando y se pasa a los mismos bits que el de Xbox.
using System; using System.Collections.Generic; using System.Runtime.InteropServices; using System.Windows; using System.Windows.Interop;
using System.Windows.Media;

static class MandoPs {
    [StructLayout(LayoutKind.Sequential)] struct Disp { public ushort Pag, Uso; public uint Fl; public IntPtr W; }
    [DllImport("user32.dll", SetLastError = true)] static extern bool RegisterRawInputDevices(Disp[] d, uint n, uint tam);
    [DllImport("user32.dll")] static extern uint GetRawInputData(IntPtr h, uint q, IntPtr b, ref uint tam, uint cab);
    [DllImport("user32.dll")] static extern uint GetRawInputDeviceInfo(IntPtr h, uint q, IntPtr b, ref uint tam);
    static readonly Dictionary<IntPtr, int> cual = new Dictionary<IntPtr, int>(), pulsa = new Dictionary<IntPtr, int>(); static IntPtr buf; static uint tamBuf; static byte[] r = new byte[600];
    public static volatile int Bot; public static volatile bool Hay;
    public static bool Engancha(IntPtr h) { var s = HwndSource.FromHwnd(h); if (s != null) s.AddHook(Oye); var d = new[] { new Disp { Pag = 1, Uso = 5, Fl = 0x2100, W = h }, new Disp { Pag = 1, Uso = 4, Fl = 0x2100, W = h } }; return RegisterRawInputDevices(d, 2, (uint)Marshal.SizeOf(typeof(Disp))); }
    // 1 = DualShock 4, 2 = su adaptador USB, 3 = DualSense, 0 = no es de PlayStation
    public static int Modelo(uint vid, uint pid) { return vid != 0x054C ? 0 : pid == 0x05C4 || pid == 0x09CC ? 1 : pid == 0x0BA0 ? 2 : pid == 0x0CE6 || pid == 0x0DF2 ? 3 : 0; }
    static int DeQuien(IntPtr h) { int m; if (cual.TryGetValue(h, out m)) return m; uint t = 32; var p = Marshal.AllocHGlobal(32); try { Marshal.WriteInt32(p, 32); if (GetRawInputDeviceInfo(h, 0x2000000B, p, ref t) != uint.MaxValue && Marshal.ReadInt32(p, 4) == 2) m = Modelo((uint)Marshal.ReadInt32(p, 8), (uint)Marshal.ReadInt32(p, 12)); } finally { Marshal.FreeHGlobal(p); } cual[h] = m; return m; }
    static IntPtr Oye(IntPtr w, int msg, IntPtr wp, IntPtr lp, ref bool hecho) {
        if (msg == 0xFE) { cual.Remove(lp); if (pulsa.Remove(lp)) Junta(); return IntPtr.Zero; }
        if (msg != 0xFF) return IntPtr.Zero; uint cab = (uint)(8 + 2 * IntPtr.Size), t = 0; if (GetRawInputData(lp, 0x10000003, IntPtr.Zero, ref t, cab) != 0 || t < cab + 8) return IntPtr.Zero;
        if (t > tamBuf) { if (buf != IntPtr.Zero) Marshal.FreeHGlobal(buf); buf = Marshal.AllocHGlobal((int)t); tamBuf = t; } if (GetRawInputData(lp, 0x10000003, buf, ref t, cab) == uint.MaxValue || Marshal.ReadInt32(buf) != 2) return IntPtr.Zero;
        var h = Marshal.ReadIntPtr(buf, 8); int m = DeQuien(h); if (m == 0) return IntPtr.Zero; int n = Marshal.ReadInt32(buf, (int)cab), c = Marshal.ReadInt32(buf, (int)cab + 4); if (n < 8 || c < 1 || n > r.Length || cab + 8 + (long)n * c > t) return IntPtr.Zero;
        Marshal.Copy(new IntPtr(buf.ToInt64() + cab + 8 + (long)n * (c - 1)), r, 0, n); int b = Lee(m, r, n); if (b < 0) return IntPtr.Zero; int a; if (!pulsa.TryGetValue(h, out a) || a != b) { pulsa[h] = b; Junta(); } Hay = true; return IntPtr.Zero; }
    static void Junta() { int b = 0; foreach (int q in pulsa.Values) b |= q; Bot = b; }
    // Devuelve los botones como los de Xbox, o -1 si el mensaje no trae botones
    public static int Lee(int m, byte[] d, int n) {
        int ej, bo; if (m == 3) { if (d[0] == 0x31) { ej = 2; bo = 9; } else if (d[0] == 1) { ej = 1; bo = n == 64 ? 8 : 5; } else return -1; } else if (d[0] == 0x11) { ej = 3; bo = 7; } else if (d[0] == 1) { ej = 1; bo = 5; } else return -1;
        if (n < bo + 2 || (m == 2 && (n < 32 || (d[31] & 4) != 0))) return -1; int b = 0, cr = d[bo] & 15, x = d[ej], y = d[ej + 1];
        if (cr == 7 || cr < 2) b |= 1; if (cr >= 1 && cr <= 3) b |= 8; if (cr >= 3 && cr <= 5) b |= 2; if (cr >= 5 && cr <= 7) b |= 4;
        if (x < 58) b |= 4; if (x > 198) b |= 8; if (y < 58) b |= 1; if (y > 198) b |= 2;
        if ((d[bo] & 0x20) != 0) b |= 0x1000; if ((d[bo] & 0x40) != 0) b |= 0x2000; if ((d[bo] & 0x10) != 0) b |= 0x4000; if ((d[bo] & 0x80) != 0) b |= 0x8000;
        if ((d[bo + 1] & 1) != 0) b |= 0x100; if ((d[bo + 1] & 2) != 0) b |= 0x200; if ((d[bo + 1] & 0x10) != 0) b |= 0x20; if ((d[bo + 1] & 0x20) != 0) b |= 0x10; return b; }
}

partial class Escena {
    public bool EsPs;
    // Cruz, circulo, cuadrado y triangulo con sus colores
    double GlifoPs(DrawingContext d, string id, double x, double cy) { uint c = id == "A" ? 0x8FB4F0u : id == "B" ? 0xF0707Au : id == "X" ? 0xE59AD0u : 0x62D6B4u; double q = x + 18; var p = P(c, 1, 3); d.DrawEllipse(B(0x120A1C, 1), P(0xCFC3DA, .75, 1.8), new Point(q, cy), 17, 17);
        if (id == "A") { d.DrawLine(p, new Point(q - 6.5, cy - 6.5), new Point(q + 6.5, cy + 6.5)); d.DrawLine(p, new Point(q + 6.5, cy - 6.5), new Point(q - 6.5, cy + 6.5)); } else if (id == "B") d.DrawEllipse(null, p, new Point(q, cy), 7.6, 7.6); else if (id == "X") d.DrawRectangle(null, p, new Rect(q - 6.7, cy - 6.7, 13.4, 13.4));
        else { d.DrawLine(p, new Point(q, cy - 8.5), new Point(q + 8.2, cy + 5.2)); d.DrawLine(p, new Point(q + 8.2, cy + 5.2), new Point(q - 8.2, cy + 5.2)); d.DrawLine(p, new Point(q - 8.2, cy + 5.2), new Point(q, cy - 8.5)); } return 36; }
}
