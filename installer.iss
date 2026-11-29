[Setup]
AppName=ABRA FINANCES
AppVersion=4.1
AppPublisher=SAVVY SOFT
DefaultDirName={autopf}\ABRA FINANCES
DefaultGroupName=ABRA FINANCES
OutputDir=Output
OutputBaseFilename=ABRA_FINANCES_Setup
Compression=lzma
SolidCompression=yes
ArchitecturesInstallIn64BitMode=x64compatible
PrivilegesRequired=admin

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "dist\ABRA FINANCES\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\ABRA FINANCES"; Filename: "{app}\ABRA FINANCES.exe"
Name: "{autodesktop}\ABRA FINANCES"; Filename: "{app}\ABRA FINANCES.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\ABRA FINANCES.exe"; Description: "{cm:LaunchProgram,ABRA FINANCES}"; Flags: nowait postinstall skipifsilent
