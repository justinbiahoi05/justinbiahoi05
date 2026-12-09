# Cosmic Engineer - kiểm chứng và bảo trì

Tinh chỉnh ngày **10/12/2026**, theo Asia/Bangkok. Giữ nguyên concept,
Aurora Veil, Neural Pulse Lattice, Tech Sphere, bốn mission graphics,
attribution/license và workflow Pac-Man. Mọi cập nhật ở nhánh
`cosmic-engineer-profile`; chỉ merge sau khi chủ repository xem và đồng ý.

## Những thay đổi cuối

- Rút gọn giới thiệu; neural panel tập trung vào hướng kỹ thuật, bảng hồ sơ
  chỉ giữ học vấn, GPA và TOEIC. Kinh nghiệm FAU nằm ở section riêng.
- Hiển thị **TOEIC Listening & Reading: 795/990 (December 2026)**, bỏ điểm thành phần.
- Đổi câu mở đầu Technology Orbit đúng yêu cầu và dùng **Programming Languages**.
- Ghi rõ vai trò đã xác nhận trên portfolio; rút gọn mô tả đóng góp từng dự án.
- Giữ **50K+ downloads on Google Play** cho VNC Viewer.
- Giữ link XRecorder theo yêu cầu chủ repository để dùng khi public lại;
  case study portfolio vẫn truy cập được.
- Mô tả gọn Smart Trash và SafeBite đúng phạm vi prototype, không thêm metric.
- Thu gọn neural panel và Tech Sphere; Aurora được phục hồi tỷ lệ gốc theo yêu cầu mới.
- Dùng ASCII hyphen trong nội dung profile ở nơi phù hợp.
- Dọn 12 tệp chỉ phục vụ review cũ: bốn screenshots, năm JSON snapshot,
  script chụp ảnh và hai ghi chú debug. Bằng chứng review cũ vẫn ở commit `2adf42e`.

## Vai trò và nguồn

### Bổ sung Markdown Tricks

Đã đọc bản gốc Light / Dark Switcher, Collapsible Projects và copy block Aurora Veil
ở revision upstream đã ghi trong ATTRIBUTION. Dùng HTML native, không thêm JavaScript,
dependency hay GitHub Actions. Các SVG ngoài Aurora, palette và animation giữ nguyên.

### Tinh chỉnh Aurora theo hình tham chiếu

- Bỏ toàn bộ thanh tối phía trên, nhãn DHH / COSMIC ENGINEER và slogan trên thanh.
- Khôi phục canvas desktop 1200x420, grain và highlight mint từ template gốc.
- Tên dùng serif nghiêng màu kem, glow nhẹ dưới lớp chữ rõ; giữ chức danh và địa điểm.
- Bo góc trên artwork bằng clipPath; mobile vẫn chia chức danh thành hai dòng.
- PASS: ảnh nhúng ở 1440px/390px trên Light/Dark, chuyển động và reduced motion,
  text clipping/overlap, XML, asset references và git diff --check.
- Ảnh mới lưu ngoài repository trong thư mục tạm `cosmic-aurora-refinement`.

Các mục Markdown Tricks bên dưới vẫn được giữ trong README.

- Aurora dùng ảnh căn giữa rộng 100%, vẫn chọn đúng bản mobile/reduced motion.
  Bảng giới thiệu theo mẫu 80% gồm currently, building và liên hệ cá nhân.
  Không dùng employer, hoạt động writing, trích dẫn hoặc tài khoản mẫu của Jane Doe.
- Ba mission chính dùng details mở sẵn để giữ vai trò, stack và liên kết hiển thị.
  Further Missions đóng mặc định, chứa News Aggregator, Smart Trash và SafeBite.
  Giữ cả bốn mission graphics và không lồng details nhiều cấp.
- Pac-Man đã có picture đúng cặp ảnh Light/Dark và fallback Light; giữ nguyên
  các đường dẫn output và workflow. Chỉ xác minh lựa chọn theme local, chưa có
  lần chạy GitHub Actions hay file graph thật để xác nhận runtime.
- GitHub Markdown API giữ bốn details, ba thuộc tính open, summary, picture,
  media query và width/align. GitHub bỏ border="0"; viền bảng mặc định có thể còn.
- Preview desktop 1440px và mobile 390px ở Light/Dark: không tràn ngang, ảnh local
  tải được, ba mission chính hiện sẵn. Enter/Space mở và đóng từng nhóm được;
  Further Missions mở ra đầy đủ tên, vai trò, stack, hình và liên kết.
- Reduced motion vẫn chọn static assets. Ảnh trước/sau và bản Further Missions
  đã mở được lưu ngoài repository trong thư mục tạm `cosmic-markdown-tricks`.

Chủ repository đã cho phép chia commit và push các cập nhật này lên
cosmic-engineer-profile để review. Chưa merge vào master.

Đã đọc các case study hiện tại bằng truy cập public không đăng nhập:

| Dự án | Vai trò xác nhận |
| --- | --- |
| [File Storage & Sharing](https://danghoanghuy-portfolio.vercel.app/en/projects/file-storage) | Sole Software Developer (Team Project) |
| [3HRecorder](https://danghoanghuy-portfolio.vercel.app/en/projects/3hrecorder) | Team Lead & Developer |
| [VNC Viewer](https://danghoanghuy-portfolio.vercel.app/en/projects/vnc-viewer) | Software Developer / Contributor |
| [News Aggregator](https://danghoanghuy-portfolio.vercel.app/en/projects/news-aggregator) | End-to-End Developer |

[Google Play](https://play.google.com/store/apps/details?id=org.termuxstudio.vncviewer)
vẫn hiển thị 50K+. URL web và GitHub API của XRecorder đều trả 404 khi không
đăng nhập ở lần kiểm tra gần nhất. Chủ repository yêu cầu giữ link vì sẽ public lại.
Smart Trash và SafeBite đã đối chiếu với portfolio và README public;
không mô tả SafeBite là hoàn toàn offline hoặc bảo đảm an toàn thực phẩm.

Học vấn, GPA, FAU và TOEIC đối chiếu với
[CV](https://danghoanghuy-portfolio.vercel.app/resume.pdf) và
[About](https://danghoanghuy-portfolio.vercel.app/en/about). Giữ DUT,
Engineer's Degree in Software Engineering, 2023-Present, GPA 3.30/4.00,
FAU Mobile Developer Intern; ngày kết thúc được chủ repository cập nhật trong README
thành December 2026 (bắt đầu September 2025), thay cho Present ở CV/portfolio đã đọc.
Không gán Team Lead
cho VNC Viewer hoặc đưa source độc quyền vào repository.

## Các tệp cần giữ

| Đường dẫn | Mục đích |
| --- | --- |
| `README.md` | Profile và các liên kết chính |
| `assets/*.svg` | Ba hình desktop và bốn mission graphics |
| `assets/mobile/*.svg` | Ba layout/crop cho mobile |
| `assets/still/*.svg` | Sáu bản không animation cho reduced motion |
| `.github/workflows/pacman.yml` | Sinh contribution graph thật và xuất nhánh output |
| `tools/profile.json`, `tools/build-assets.mjs` | Nội dung và công cụ tạo SVG |
| `tools/vendor/` | SVG gốc và official fill engine để tái tạo |
| `tools/preview.py`, `docs/preview.html` | Preview local từ README và asset thật |
| `tools/validate.py` | Kiểm tra nội dung, XML, paths và workflow local |
| `ATTRIBUTION.md`, `licenses/` | Nguồn, SHA và MIT notice |
| `.gitattributes` | Line ending nhất quán |
| Tài liệu này | Nguồn xác minh, giới hạn và cách bảo trì |

## Kết quả kiểm tra cuối

| Kiểm tra | Trạng thái |
| --- | --- |
| Markdown, supported HTML, 17 local paths và placeholder | PASS |
| XML, IDs, self-contained references của 16 SVG xuất bản | PASS |
| Desktop 1440px và mobile 390px trên Light/Dark | PASS |
| Clipping và overflow, gồm năm pha quỹ đạo | PASS |
| Animation qua ảnh img; reduced-motion selection và static stability | PASS |
| GitHub Markdown API giữ picture/media query và nội dung mission | PASS |
| Các external URLs hiện có ngoài XRecorder và workflow/output tương lai | PASS - HTTP 200 |
| XRecorder | HTTP 404 ở lần kiểm tra gần nhất - giữ link theo yêu cầu để public lại sau |
| Workflow YAML, permissions, pinned actions và output paths | PASS - workflow không thay đổi |
| `git diff --check` | PASS |
| Thực thi GitHub Actions và hai SVG Pac-Man | NOT RUN - cần merge và lần chạy thành công đầu tiên |
| Profile thật trên master/GitHub mobile app | NOT RUN - chờ chủ repository duyệt merge |

Ảnh chụp mới được lưu ngoài repository trong thư mục tạm
`cosmic-final-review`: 1440px Light/Dark, 390px Light/Dark và 390px Dark reduced motion.
Không đưa lại ảnh chụp hoặc JSON kiểm tra vào source profile. Preview local
mô phỏng styling GitHub, không phải bằng chứng runtime của GitHub Actions.

## Preview và bảo trì

Mở [preview.html](./preview.html) trực tiếp, hoặc chạy:

```powershell
node tools/build-assets.mjs
python -m pip install markdown-it-py==4.3.0 PyYAML==6.0.4
python tools/preview.py --serve
```

Địa chỉ: `http://127.0.0.1:8765/docs/preview.html`; Ctrl+C để dừng.
Sau khi sửa nội dung, tạo lại preview rồi kiểm tra:

```powershell
python tools/validate.py
git diff --check
```

Nguồn template và license được giữ nguyên trong `tools/vendor/`, `licenses/`
và [ATTRIBUTION.md](../ATTRIBUTION.md). Không cần npm dependencies hoặc frontend runtime.

## Pac-Man và giới hạn còn lại

Workflow chỉ chạy trên **master**, hằng ngày lúc **14:47 giờ Việt Nam**
(`47 7 * * *` UTC), hỗ trợ manual dispatch. Merge thay đổi workflow vào master
sẽ kích hoạt lần chạy đầu. Hai actions pin SHA; job chỉ có `contents: write`,
dùng built-in GITHUB_TOKEN, không PAT hay GitHub Pages hosting.

Nhánh **output** chứa `pacman-contribution-graph.svg` và
`pacman-contribution-graph-dark.svg`; tên và URL khớp README. Không xóa nhánh
này khi dọn feature branch. Chưa có ảnh contribution thật trước lần chạy đầu;
không dùng dữ liệu giả. Analytics của generator upstream được ghi trong ATTRIBUTION.

GitHub quản lý padding bên ngoài README và loại bỏ CSS tùy ý. Client không hỗ trợ
SMIL có thể hiển thị ảnh tĩnh. Ba template chính có reduced-motion variants;
Pac-Man upstream chưa cung cấp output static/reduced-motion riêng.
Khôi phục thay đổi đã merge bằng `git revert -m 1 <merge-commit>` trên nhánh mới,
review rồi merge bản revert, không cần reset hoặc force-push.
