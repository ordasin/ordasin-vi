// Fondo realista: el mar, el cielo y la ciudad los pinta la grafica (realista\mar.hlsl). Las palmeras van delante y se mueven con el viento.
using System; using System.Collections.Generic; using System.IO; using System.Reflection; using System.Threading; using System.Windows; using System.Windows.Controls; using System.Windows.Media; using System.Windows.Media.Effects; using System.Windows.Media.Imaging; using System.Windows.Media.Media3D; using System.Windows.Shapes;

class Mar : ShaderEffect {
    static DependencyProperty C4(string n, int i) { return DependencyProperty.Register(n, typeof(Point4D), typeof(Mar), new UIPropertyMetadata(new Point4D(), PixelShaderConstantCallback(i))); }
    static DependencyProperty Im(string n, int i) { return RegisterPixelShaderSamplerProperty(n, typeof(Mar), i, SamplingMode.Bilinear); }
    public static readonly DependencyProperty[] K = { C4("Tie", 0), C4("Sol", 1), C4("CSol", 2), C4("CZen", 3), C4("CHor", 4), C4("CLuz", 5), C4("CSom", 6), C4("CAgua", 7), C4("CCiu", 8) };
    static readonly DependencyProperty P0 = Im("Input", 0), P1 = Im("Olas", 1), P2 = Im("Ciudad", 2), P3 = Im("Luces", 3);
    static Brush Br(ImageSource i) { var b = new ImageBrush(i); b.Freeze(); return b; }
    public Mar(Stream ps, ImageSource olas, ImageSource ciudad, ImageSource luces) { var p = new PixelShader(); p.SetStreamSource(ps); PixelShader = p; SetValue(P1, Br(olas)); SetValue(P2, Br(ciudad)); SetValue(P3, Br(luces)); UpdateShaderValue(P0); UpdateShaderValue(P1); UpdateShaderValue(P2); UpdateShaderValue(P3); foreach (var k in K) UpdateShaderValue(k); }
    public void Pon(int i, double a, double b, double c, double d) { SetValue(K[i], new Point4D(a, b, c, d)); }
}

class Realista : Grid {
    // Por tema: sol(x,y,tamaño,brillo) luz+halo cenit+estrellas horizonte+nubes nubeSol+luces nubeSombra+luna agua+exposicion ciudad+bruma
    static readonly double[][] Hora = {
        new[] { -.12, .46, .030, 14,   1.0, .93, .78, 1.0,   .045, .17, .50, 0,   .44, .62, .80, .44,   1.25, 1.22, 1.16, 0,   .42, .50, .62, 0,   .008, .105, .135, .92,   1.0, .97, .93, .27 },
        new[] { -.12, .092, .042, 9,   1.0, .42, .13, 1.7,   .022, .040, .17, .35,   .80, .23, .11, .50,   1.45, .42, .20, 1.1,   .11, .055, .15, 0,   .008, .020, .050, .86,   .07, .045, .075, .16 },
        new[] { -.10, .43, .036, 1.6,   .55, .66, .90, .32,   .0025, .006, .022, 1.5,   .022, .042, .095, .43,   .10, .135, .21, 1.6,   .008, .013, .03, 1,   .0012, .006, .014, 1.35,   .035, .045, .075, .22 },
        new[] { -.12, .125, .052, 6,   1.0, .26, .46, 1.0,   .004, .060, .13, .7,   .60, .10, .34, .50,   .95, .22, .60, 2.2,   .02, .10, .19, 0,   .002, .050, .070, .92,   .035, .05, .11, .12 } };
    static readonly double[][] TintePalma = { new[] { 1.02, 1.0, .92 }, new[] { .24, .13, .13 }, new[] { .10, .13, .20 }, new[] { .20, .17, .27 } };
    readonly Canvas c = new Canvas { Width = 1920, Height = 1080, ClipToBounds = true }, cap = new Canvas { Width = 1920, Height = 1080 }; readonly BitmapCache cache = new BitmapCache(.75) { SnapsToDevicePixels = false }; readonly Rectangle agua = new Rectangle { Width = 1920, Height = 1080, Fill = Brushes.Black };
    readonly List<RotateTransform> giros = new List<RotateTransform>(), troncos = new List<RotateTransform>(); readonly List<TranslateTransform> pasos = new List<TranslateTransform>(); readonly List<double> hondo = new List<double>(); readonly List<Image[]> pal = new List<Image[]>();
    Mar mar; BitmapSource[] im; BitmapSource[] tinte; int tema = -1; public bool Listo; public double Calidad = 1, T, CamX, CamY; double escala = 1; double[] act; public Brush Vidrio;
    public static bool Puede { get { return RenderCapability.Tier >> 16 >= 2 && RenderCapability.IsPixelShaderVersionSupported(3, 0); } }
    static Stream R(string n) { return Assembly.GetExecutingAssembly().GetManifestResourceStream(n); }
    static BitmapSource Lee(string n) { using (var s = R(n)) { var b = new FormatConvertedBitmap(BitmapFrame.Create(s, BitmapCreateOptions.PreservePixelFormat | BitmapCreateOptions.IgnoreColorProfile, BitmapCacheOption.OnLoad), PixelFormats.Pbgra32, null, 0); var w = new WriteableBitmap(b); w.Freeze(); return w; } }
    static BitmapSource Tine(BitmapSource b, double[] k) { int w = b.PixelWidth, h = b.PixelHeight; var p = new byte[w * h * 4]; b.CopyPixels(p, w * 4, 0); for (int i = 0; i < p.Length; i += 4) { p[i] = (byte)Math.Min(p[i + 3], p[i] * k[2]); p[i + 1] = (byte)Math.Min(p[i + 3], p[i + 1] * k[1]); p[i + 2] = (byte)Math.Min(p[i + 3], p[i + 2] * k[0]); } var r = BitmapSource.Create(w, h, 96, 96, PixelFormats.Pbgra32, null, p, w * 4); r.Freeze(); return r; }

    public Realista() { IsHitTestVisible = false; cap.CacheMode = cache; c.Children.Add(agua); cap.Children.Add(c); Children.Add(new Viewbox { Stretch = Stretch.UniformToFill, Child = cap, HorizontalAlignment = HorizontalAlignment.Center, VerticalAlignment = VerticalAlignment.Center }); ClipToBounds = true;
        for (int i = 0; i < Px.Length; i++) Palmera(Px[i], Py[i], new[] { .40, .36, .52, .80 }[i], new[] { 1, -1, -1, 1 }[i], new[] { .08, .07, .14, .30 }[i]);
        var peq = new Rectangle { Width = 240, Height = 135, Fill = new BitmapCacheBrush(cap), Effect = new BlurEffect { Radius = 7, KernelType = KernelType.Gaussian, RenderingBias = RenderingBias.Performance } }; var caja = new Canvas { Width = 240, Height = 135, ClipToBounds = true }; Canvas.SetLeft(peq, -6); Canvas.SetTop(peq, -6); peq.Width += 12; peq.Height += 12; caja.Children.Add(peq); var sal = new Canvas { Width = 240, Height = 135, CacheMode = new BitmapCache(1) }; sal.Children.Add(caja); sal.Measure(new Size(240, 135)); sal.Arrange(new Rect(0, 0, 240, 135)); Vidrio = new BitmapCacheBrush(sal); }
    void Palmera(double x, double y, double e, int lado, double h) { var g = new Canvas(); var t = new Image { Width = 420, Height = 1300 }; var q = new Image { Width = 1400, Height = 1400 }; Canvas.SetLeft(t, -110); Canvas.SetTop(t, -1300); Canvas.SetLeft(q, 190 - 700); Canvas.SetTop(q, -1262 - 700); var gq = new RotateTransform(0, 700, 700); q.RenderTransform = gq; g.Children.Add(t); g.Children.Add(q); var gt = new RotateTransform(); var tr = new TranslateTransform(x, y); var m = new TransformGroup(); m.Children.Add(new ScaleTransform(e * lado, e)); m.Children.Add(gt); m.Children.Add(tr); g.RenderTransform = m; RenderOptions.SetBitmapScalingMode(g, BitmapScalingMode.HighQuality); giros.Add(gq); troncos.Add(gt); pasos.Add(tr); hondo.Add(h); pal.Add(new[] { t, q }); c.Children.Add(g); }

    // Lee las imagenes aparte para no frenar el menu
    public void Carga(int tm, Action fin) { var d = Dispatcher; tema = tm; ThreadPool.QueueUserWorkItem(o => { try { var l = new[] { Lee("olas.png"), Lee("ciudad.png"), Lee("luces.png"), Lee("tronco.png"), Lee("copa.png") }; var ti = new[] { Tine(l[3], TintePalma[tm]), Tine(l[4], TintePalma[tm]) }; d.BeginInvoke(new Action(() => { im = l; tinte = ti; mar = new Mar(R("mar.ps"), l[0], l[1], l[2]); agua.Effect = mar; act = (double[])Hora[tm].Clone(); Viste(); Listo = true; Avanza(0, 0, 0); fin(); })); } catch (Exception) { d.BeginInvoke(fin); } }); }
    void Viste() { foreach (var p in pal) { p[0].Source = tinte[0]; p[1].Source = tinte[1]; } }
    public void PonTema(int tm) { if (!Listo || tm == tema) return; tema = tm; var d = Dispatcher; ThreadPool.QueueUserWorkItem(o => { var ti = new[] { Tine(im[3], TintePalma[tm]), Tine(im[4], TintePalma[tm]) }; d.BeginInvoke(new Action(() => { if (tema != tm) return; tinte = ti; Viste(); })); }); }
    // mx, my: hacia donde mira la camara (-1 a 1)
    public void Avanza(double dt, double mx, double my) { if (!Listo) return; T += dt; double k = 1 - Math.Exp(-dt * 2.6); CamX += (mx - CamX) * k; CamY += (my - CamY) * k; double kk = dt == 0 ? 1 : 1 - Math.Exp(-dt * 2.2); var h = Hora[tema]; for (int i = 0; i < h.Length; i++) act[i] += (h[i] - act[i]) * kk;
        double cx = CamX * .045 + Math.Sin(T * .13) * .006, cy = CamY * .012 + Math.Sin(T * .47) * .0022; mar.Pon(0, T + 40, 16 / 9.0, cx, cy); for (int i = 0; i < 8; i++) mar.Pon(i + 1, act[i * 4], act[i * 4 + 1], act[i * 4 + 2], act[i * 4 + 3]);
        for (int i = 0; i < giros.Count; i++) { double f = i * 1.7, r = .6 + .4 * Math.Sin(T * .21 + f); giros[i].Angle = (Math.Sin(T * .9 + f) * 1.5 + Math.Sin(T * 2.3 + f * 2) * .45) * r; troncos[i].Angle = Math.Sin(T * .62 + f) * .5 * r; }
        for (int i = 0; i < pasos.Count; i++) { pasos[i].X = Px[i] - cx * 1080 * hondo[i] * 4; pasos[i].Y = Py[i] + cy * 1080 * (1 + hondo[i] * 3); }
        double z = Math.Max(ActualWidth / 1920, ActualHeight / 1080); var s = PresentationSource.FromVisual(this); if (s != null && s.CompositionTarget != null) z *= s.CompositionTarget.TransformToDevice.M11; z = Math.Max(.25, Math.Min(2, z * Calidad)); if (Math.Abs(z - escala) > .001) { escala = z; cache.RenderAtScale = z; } }
    static readonly double[] Px = { 330, 1640, 1890, -150 }, Py = { 1130, 1110, 1190, 1290 };
}
