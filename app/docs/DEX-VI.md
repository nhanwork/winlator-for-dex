# Winlator DeX — Hướng dẫn tiếng Việt

Bản Winlator chỉ chạy trên Samsung DeX / chế độ desktop, ưu tiên làm việc
văn phòng: chuột tuyệt đối, không bao giờ bị kẹt chuột, có giao diện
tiếng Việt.

## Yêu cầu

Máy đang ở chế độ Samsung DeX hoặc có màn hình ngoài. Mở trên điện thoại
thường, ứng dụng sẽ báo và tự thoát.

## Chuột

- Không tự giữ (capture) chuột ngoài; guest giãn đầy khung hình nên hai con trỏ bám 1:1.
- `Ctrl+Alt+G` mở menu; vuốt từ mép trái hoặc nhấn Back để mở sidebar trái.
- Mặc định không giữ (capture) chuột; guest giãn đầy khung hình nên con trỏ ảo bám 1:1 với chuột DeX tới sát rìa.
- Hỗ trợ chuột giữa và cuộn ngang trong Wine.

## Sidebar trái

Không còn nút nổi đè lên màn hình Wine. Vuốt từ mép trái, nhấn Back hoặc
`Ctrl+Alt+G` để mở sidebar: bàn phím, thả chuột, task manager, cửa sổ đang mở,
kính phóng, hiệu ứng màn hình, trợ giúp và thoát.

## Copy/paste

Mặc định trên DeX đồng bộ clipboard dạng văn bản hai chiều Android ↔ Wine.
Clipboard Android đổi là đẩy vào ngay; clipboard Wine được đọc qua X11 selection
rồi copy về Android. Có thể tắt đồng bộ Android → Wine trong Cài đặt.

## Cài EXE và tạo lối tắt

Menu container > **Cài EXE** mở bộ chọn file Android tại thư mục `Download`.
Bộ lọc cho phép mọi file; đuôi `.exe` được kiểm tra rồi copy vào
`C:\Program Files\DeX Apps` trước khi chạy trong container đã chọn. Sau khi
Wine thoát, các `.lnk` mới trong Start Menu được tạo thành lối tắt desktop.
`Uninstall Apps` mở `C:\windows\system32\appwiz.cpl`.

## Cấu hình khuyên dùng (Galaxy S25+ / Snapdragon 8 Elite)

- Màn hình container: 1920x1080 khi tạo mới trên DeX, có sẵn mức 2560x1440.
- Đồ họa: Turnip (tự chọn cho Adreno) + Gladio.
- DX wrapper: mặc định WineD3D (hợp app văn phòng nhất); cần 3D thì đổi DXVK từng máy.
- Khởi động: Normal (đủ dịch vụ) cho tương thích cao nhất.
- Box64: Performance. Biến môi trường: WINEESYNC=1,
  WINEDLLOVERRIDES=powershell.exe=d (tạo sẵn cho container mới trên DeX).

## Tiếng Việt

Cài đặt > Ngôn ngữ > Tiếng Việt. Chuỗi nào chưa dịch sẽ hiện tiếng Anh.
Ứng dụng Wine nhận LC_ALL=vi_VN.UTF-8 khi đã chọn tiếng Việt.

## Lấy log khi crash

Mỗi phiên chạy ghi vào `Documents/WinlatorDeX/logs.txt`. Crash của app nối thêm
vào `Documents/WinlatorDeX/crash.txt`. Mốc khởi động nằm trong
`Documents/WinlatorDeX/startup.log`. Gửi cả ba file khi báo lỗi.

## Lấy file APK

Tải bản mới nhất ở mục [Releases](https://github.com/nhanwork/winlator-for-dex/releases)
nếu có. Hoặc build local bằng Android SDK/NDK:

```sh
cd app
./gradlew assembleDebug
```

APK nằm ở `app/app/build/outputs/apk/debug/app-debug.apk` nếu chạy từ thư mục
repo. Package là `com.winlator.dex`; renderer native và driver Wine dùng chung
rootfs độc lập `/data/data/com.winlator.dex/r`.

## Kho source

Biến thể DeX độc lập nằm tại [nhanwork/winlator-for-dex](https://github.com/nhanwork/winlator-for-dex).
Không cần repo hay package gốc lúc chạy.
