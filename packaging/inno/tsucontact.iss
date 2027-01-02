; Bộ cài Windows của TsuContact (Inno Setup 6) - đóng gói thư mục PyInstaller onedir (TSU_ONEDIR=1).
; Lý do có bộ cài: PyInstaller onefile bị phần mềm diệt virus học máy báo nhầm (DISTRIBUTION_TRUST mục 3,
; ISS-20261121-2340-3857). Đo VirusTotal 22/11/2026: lzma2/max KHÔNG solid = 0/74; solid = 1/74; zip = 1/74 - giữ mặc định. Cài theo người dùng, KHÔNG cần quyền quản trị; có lối tắt Start Menu và trình gỡ cài đặt.
; Dựng: qua scripts/build-win.ps1 (truyền /DAppVersion /DSourceDir /DOutputBase /DPublisher /DPublisherUrl /DSupportUrl /DUpdatesUrl /DCopyright).

#ifndef AppVersion
  #error Thiếu /DAppVersion
#endif
#ifndef SourceDir
  #error Thiếu /DSourceDir
#endif
#ifndef Compression
  #define Compression "lzma2/max"
#endif
#ifndef Solid
  #define Solid "no"
#endif
#ifndef OutputBase
  #error Thiếu /DOutputBase
#endif
; Định danh hiển thị + URL lấy từ src/app_info.py (một chỗ cấu hình, TM7 B9) qua scripts/build-win.ps1.
#ifndef Publisher
  #error Thiếu /DPublisher (PUBLISHER_DISPLAY)
#endif
#ifndef PublisherUrl
  #error Thiếu /DPublisherUrl (ECOSYSTEM_URL)
#endif
#ifndef SupportUrl
  #error Thiếu /DSupportUrl (SUPPORT_URL)
#endif
#ifndef UpdatesUrl
  #error Thiếu /DUpdatesUrl (SUPPORT_URL/tai-ve/)
#endif
#ifndef Copyright
  #error Thiếu /DCopyright (COPYRIGHT)
#endif

[Setup]
; AppId cố định - KHÔNG đổi, đổi là bản cài mới không nhận ra bản cũ để nâng cấp/gỡ.
AppId={{6F1C2B7E-4A0D-4E5B-9C3A-7D2E1B8F4C60}
AppName=TsuContact
AppVersion={#AppVersion}
AppVerName=TsuContact {#AppVersion}
AppPublisher={#Publisher}
AppPublisherURL={#PublisherUrl}
AppSupportURL={#SupportUrl}
AppUpdatesURL={#UpdatesUrl}
AppCopyright={#Copyright}
VersionInfoVersion={#AppVersion}.0
VersionInfoCompany={#Publisher}
VersionInfoDescription=TsuContact - bộ cài
VersionInfoProductName=TsuContact
; Cài theo người dùng vào thư mục TsuMIND chung (INSTALL_LOCATIONS mục 2). Bản cũ cài theo người dùng: UsePreviousAppDir (mặc định yes)
; giữ thư mục cũ khi nâng cấp. Bản cũ cài cho mọi người dùng (Program Files) không được nâng cấp: người dùng gỡ trước (Phase CN1).
DefaultDirName={userpf}\TsuMIND\TsuContact
DefaultGroupName=TsuMIND
DisableProgramGroupPage=yes
DisableReadyPage=yes
; Bỏ màn chọn thư mục: bản cài lại giữ thư mục cũ, muốn đổi chỗ thì chạy bộ cài kèm /DIR="..." (PACKAGING.md mục 3.3).
DisableDirPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
; Điều khoản dẫn bằng địa chỉ ở màn tuỳ chọn, không hiện cả văn bản giấy phép.
SetupIconFile=..\..\assets\icons\app.ico
; Ảnh sinh từ logo bởi website/scripts/brand-assets.mjs (khối "installer" của brand.json), nhiều cỡ cho màn HiDPI.
WizardImageFile=..\..\assets\brand\app\wizard-large-164x314.bmp,..\..\assets\brand\app\wizard-large-202x386.bmp,..\..\assets\brand\app\wizard-large-269x515.bmp,..\..\assets\brand\app\wizard-large-336x643.bmp,..\..\assets\brand\app\wizard-large-430x824.bmp
WizardSmallImageFile=..\..\assets\brand\app\wizard-small-58x58.bmp,..\..\assets\brand\app\wizard-small-77x77.bmp,..\..\assets\brand\app\wizard-small-97x97.bmp,..\..\assets\brand\app\wizard-small-124x124.bmp
UninstallDisplayIcon={app}\tsucontact.exe
UninstallDisplayName=TsuContact
OutputBaseFilename={#OutputBase}
Compression={#Compression}
SolidCompression={#Solid}
WizardStyle=modern
CloseApplications=yes

[Languages]
; Chỉ tiếng Việt (PRODUCT_POLICY.md mục 1). Inno Setup không kèm bản dịch này nên tệp nằm trong repo.
Name: "vi"; MessagesFile: "Vietnamese.isl"

[Messages]
WizardSelectTasks=Cài TsuContact lên máy này
SelectTasksDesc=Cài cho riêng bạn, không cần quyền quản trị
SelectTasksLabel2=Bấm "Cài đặt" là bạn đồng ý với điều khoản tại {#SupportUrl}/terms/

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "{#SourceDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[InstallDelete]
; TM7 (30/11/2026): lối tắt đổi tên "Tsu Contact" -> "TsuContact"; xoá lối tắt tên cũ để không còn hai biểu tượng sau nâng cấp.
Type: files; Name: "{autoprograms}\Tsu Contact.lnk"
Type: files; Name: "{autodesktop}\Tsu Contact.lnk"
; Lối tắt chuyển vào nhóm TsuMIND của Start Menu: xoá lối tắt cũ ở gốc.
Type: files; Name: "{autoprograms}\TsuContact.lnk"

[Icons]
Name: "{autoprograms}\TsuMIND\TsuContact"; Filename: "{app}\tsucontact.exe"
Name: "{autodesktop}\TsuContact"; Filename: "{app}\tsucontact.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\tsucontact.exe"; Description: "{cm:LaunchProgram,TsuContact}"; Flags: nowait postinstall skipifsilent

[Code]
// Đã tắt màn xác nhận thì Inno vẫn ghi "Tiếp theo" trên màn cuối trước khi cài: đổi thành "Cài đặt" cho đúng việc nút làm.
procedure CurPageChanged(CurPageID: Integer);
begin
  if CurPageID = wpSelectTasks then
    WizardForm.NextButton.Caption := SetupMessage(msgButtonInstall);
end;
