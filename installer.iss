[Setup]
AppName=ABRA FINANCES
AppVersion=4.1.0
AppPublisher=Savvy Soft Technologies
DefaultDirName={autopf}\SavvySoft\ABRA_FINANCES
DefaultGroupName=ABRA FINANCES
OutputDir=dist_installer
OutputBaseFilename=ABRA_FINANCES_Setup
SetupIconFile=icon.ico
Compression=lzma2
SolidCompression=yes

[Files]
Source: "dist\ABRA_FINANCES.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "icon.ico"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\ABRA FINANCES"; Filename: "{app}\ABRA_FINANCES.exe"; IconFilename: "{app}\icon.ico"
Name: "{autodesktop}\ABRA FINANCES"; Filename: "{app}\ABRA_FINANCES.exe"; IconFilename: "{app}\icon.ico"

[Run]
Filename: "{app}\ABRA_FINANCES.exe"; Description: "Launch ABRA FINANCES"; Flags: nowait postinstall skipifsilent
