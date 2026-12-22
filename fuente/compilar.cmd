@echo off
rem Crea "ORDASIN VI.exe" con el compilador que ya trae Windows. / Builds the exe with the compiler that ships with Windows.
cd /d "%~dp0"
set "F=%SystemRoot%\Microsoft.NET\Framework64\v4.0.30319"
"%F%\csc.exe" /nologo /codepage:65001 /target:winexe /platform:x64 /optimize+ %~1 /out:"..\ORDASIN VI.exe" /win32icon:icono.ico /resource:Idiomas.txt,Idiomas.txt /r:"%F%\WPF\PresentationFramework.dll" /r:"%F%\WPF\PresentationCore.dll" /r:"%F%\WPF\WindowsBase.dll" /r:"%F%\System.Xaml.dll" /r:"%F%\System.Windows.Forms.dll" Lanzador.cs Textos.cs
