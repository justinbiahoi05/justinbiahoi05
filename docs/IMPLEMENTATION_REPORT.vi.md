# Báo cáo triển khai — Cosmic Engineer

Đối chiếu nguồn trong **09–10/12/2026**, hoàn tất thiết kế **10/12/2026**,
theo múi giờ Asia/Bangkok. Báo cáo ghi nhận kết quả nghiệm thu local trên nhánh
**`cosmic-engineer-profile`**. Tại thời điểm nghiệm thu ban đầu, chưa commit,
push hoặc merge. Working tree ban đầu sạch; không có thay đổi riêng của bạn
cần ghi đè hoặc di chuyển.

**Cập nhật yêu cầu 10/12/2026:** bạn đã cho phép chia thay đổi thành các commit
theo nội dung và push feature branch để review trên GitHub. Phạm vi được phép
gồm thiết kế profile, workflow Pac-Man và tài liệu/kiểm chứng; chưa bao gồm
merge vào `master`, chạy workflow hoặc thay đổi cài đặt repository.

## A. Tổng quan thiết kế

Một hệ thống màu xuyên suốt: Deep Space `#080E1C`, Aurora Cyan `#3FFFE6`,
Nebula Violet `#A78BFA`, Cosmic Blue `#4FBCFF`. Chữ sáng và đường viền dịu
được bổ sung để đọc rõ. Màu Pac-Man được giữ theo generator upstream;
phiên bản hiện tại không cung cấp input tùy chỉnh bảng màu trong action.

- **Aurora Veil:** dùng SVG gốc, giữ ba lớp turbulence/displacement, chuyển
  động seed, các ngôi sao và đường chân núi. Đổi màu về cyan/violet/blue,
  thay typography kỹ thuật, bỏ lớp grain toàn ảnh để giảm xử lý. Tên, chức
  danh đầy đủ và địa điểm có khoảng riêng, không chồng chữ.
- **Neural Pulse Lattice:** giữ 10 nút, 15 đường nối và 9 tín hiệu gốc;
  giảm nhịp chuyển động. Các nút gắn với networking, concurrency, mobile,
  AI/media; panel bên cạnh trình bày DUT, GPA, TOEIC và FAU. Đây là phần
  hồ sơ kỹ sư, không phải banner trang trí tách rời nội dung.
- **Tech Sphere:** giữ sphere shading, halo, rim và wireframe gốc. Chọn
  tám công nghệ: Java, Dart, Python, Flutter, Android, MySQL, Firebase, Git.
  Thêm counter-rotation cho từng nhãn để chữ luôn đứng thẳng, chu kỳ 44 giây.
  Bỏ ý nghĩa bán kính = thâm niên của template: nhóm màu chỉ thể hiện lĩnh vực,
  không thể hiện điểm kỹ năng hay thứ hạng.
- **Pac-Man Graph:** dùng mô hình workflow chính thức gồm generator và
  publisher. Cập nhật theo hợp đồng input thực tế đã đọc trong action hiện tại;
  không dùng các input `theme`/`output` đã lỗi thời trong sample gallery.
  Không sao chép hình minh họa hoặc số contribution mẫu làm dữ liệu cá nhân.

Các mission dùng panel SVG riêng, số thứ tự, đường nối và icon kỹ thuật cùng
ngôn ngữ thiết kế. Tên dự án, mô tả đóng góp và liên kết nằm trong HTML hỗ trợ
bởi GitHub. Hai bảng Markdown chứa hồ sơ và stack; timeline FAU dùng bảng HTML.
Thông tin tuyển dụng vẫn đọc được khi ảnh không tải. Không có React, iframe,
frontend runtime hay script trong README.

Ba hình chính có bản desktop, mobile và reduced motion. Bản mobile được tạo
từ cùng nguồn, tránh ép chữ trong layout 1200px xuống màn hình 390px. Tổng
16 SVG xuất bản khoảng **103 KB**; không tải font, icon hoặc ảnh trang trí bên ngoài.
Nguồn gốc và công cụ fill được giữ riêng để tái tạo được, không phải asset
thừa dùng trong README.

## B. Tệp tạo mới và chỉnh sửa

Chỉ `README.md` là tệp có sẵn được chỉnh sửa; các tệp còn lại được tạo mới.
Danh sách đầy đủ và mục đích:

| T?p | M?c ??ch |
| --- | --- |
| `.gitattributes` | ?n ??nh line ending cho t?i s?n v? script tr?n Windows. |
| `.github/workflows/pacman.yml` | Workflow sinh v? xu?t Pac-Man th?t sang output. |
| `ATTRIBUTION.md` | Ngu?n upstream, SHA, license v? ph?m vi t?y ch?nh. |
| `README.md` | Ch?nh s?a profile ch?nh; n?i dung v? li?n k?t truy c?p ???c. |
| `assets/aurora-veil.svg` | SVG desktop ???c t?y ch?nh t? template g?c. |
| `assets/mission-news.svg` | Panel mission t?nh theo h? m?u v? motif k? thu?t chung. |
| `assets/mission-recorder.svg` | Panel mission t?nh theo h? m?u v? motif k? thu?t chung. |
| `assets/mission-storage.svg` | Panel mission t?nh theo h? m?u v? motif k? thu?t chung. |
| `assets/mission-vnc.svg` | Panel mission t?nh theo h? m?u v? motif k? thu?t chung. |
| `assets/mobile/aurora-veil.svg` | Layout/crop ri?ng cho m?n h?nh nh?, c?ng n?n t?ng SVG g?c. |
| `assets/mobile/neural-pulse-lattice.svg` | Layout/crop ri?ng cho m?n h?nh nh?, c?ng n?n t?ng SVG g?c. |
| `assets/mobile/tech-sphere.svg` | Layout/crop ri?ng cho m?n h?nh nh?, c?ng n?n t?ng SVG g?c. |
| `assets/neural-pulse-lattice.svg` | SVG desktop ???c t?y ch?nh t? template g?c. |
| `assets/still/aurora-veil.svg` | B?n kh?ng animation cho reduced motion; mobile n?u t?n c? mobile-. |
| `assets/still/mobile-aurora-veil.svg` | B?n kh?ng animation cho reduced motion; mobile n?u t?n c? mobile-. |
| `assets/still/mobile-neural-pulse-lattice.svg` | B?n kh?ng animation cho reduced motion; mobile n?u t?n c? mobile-. |
| `assets/still/mobile-tech-sphere.svg` | B?n kh?ng animation cho reduced motion; mobile n?u t?n c? mobile-. |
| `assets/still/neural-pulse-lattice.svg` | B?n kh?ng animation cho reduced motion; mobile n?u t?n c? mobile-. |
| `assets/still/tech-sphere.svg` | B?n kh?ng animation cho reduced motion; mobile n?u t?n c? mobile-. |
| `assets/tech-sphere.svg` | SVG desktop ???c t?y ch?nh t? template g?c. |
| `docs/IMPLEMENTATION_REPORT.vi.md` | B?o c?o A?H, b?ng ki?m ch?ng v? l?nh tri?n khai/kh?i ph?c. |
| `docs/ai/INDEX.md` | Ghi ch? b?ng ch?ng v? l?i RGBA comparison v? c?ch x?c minh. |
| `docs/ai/svg-frame-comparison.md` | Ghi ch? b?ng ch?ng v? l?i RGBA comparison v? c?ch x?c minh. |
| `docs/animation-validation.json` | K?t qu? ki?m tra c? c?u tr?c; ph?n bi?t PASS/FAIL/NOT RUN. |
| `docs/github-render-validation.json` | K?t qu? ki?m tra c? c?u tr?c; ph?n bi?t PASS/FAIL/NOT RUN. |
| `docs/link-validation.json` | K?t qu? ki?m tra c? c?u tr?c; ph?n bi?t PASS/FAIL/NOT RUN. |
| `docs/preview.html` | Preview ?? render s?n; m? tr?c ti?p, d?ng asset v? n?i dung th?t. |
| `docs/screenshots/1440-dark.jpg` | ?nh ch?p to?n trang ? viewport v? theme ghi trong t?n. |
| `docs/screenshots/1440-light.jpg` | ?nh ch?p to?n trang ? viewport v? theme ghi trong t?n. |
| `docs/screenshots/390-dark.jpg` | ?nh ch?p to?n trang ? viewport v? theme ghi trong t?n. |
| `docs/screenshots/390-light.jpg` | ?nh ch?p to?n trang ? viewport v? theme ghi trong t?n. |
| `docs/validation.json` | K?t qu? ki?m tra c? c?u tr?c; ph?n bi?t PASS/FAIL/NOT RUN. |
| `docs/visual-validation.json` | K?t qu? ki?m tra c? c?u tr?c; ph?n bi?t PASS/FAIL/NOT RUN. |
| `licenses/awesome-github-profile-MIT.txt` | Gi? nguy?n th?ng b?o b?n quy?n v? MIT upstream. |
| `tools/build-assets.mjs` | T?o SVG t?y ch?nh, responsive v? reduced motion b?ng official fill engine. |
| `tools/capture-preview.py` | Ch?p b?n viewport/theme, ki?m tra geometry v? chuy?n ??ng ?nh nh?ng. |
| `tools/preview.py` | Render README th?t th?nh preview v? t?y ch?n server localhost. |
| `tools/profile.json` | Gi? tr? c? nh?n h?a v? t?m c?ng ngh? ???c ki?m tra gi?i h?n k? t?. |
| `tools/validate.py` | Ki?m tra Markdown/HTML, XML, ???ng d?n, placeholder v? workflow. |
| `tools/vendor/aurora-veil.svg` | Ngu?n SVG / fill engine upstream gi? nguy?n, d?ng ?? build l?i. |
| `tools/vendor/fill-core.mjs` | Ngu?n SVG / fill engine upstream gi? nguy?n, d?ng ?? build l?i. |
| `tools/vendor/neural-pulse-lattice.svg` | Ngu?n SVG / fill engine upstream gi? nguy?n, d?ng ?? build l?i. |
| `tools/vendor/tech-sphere.svg` | Ngu?n SVG / fill engine upstream gi? nguy?n, d?ng ?? build l?i. |

## C. Độ chính xác nội dung

Đã đọc [portfolio hiện tại](https://danghoanghuy-portfolio.vercel.app/),
[trang About](https://danghoanghuy-portfolio.vercel.app/en/about),
[trang liên hệ](https://danghoanghuy-portfolio.vercel.app/en/contact) và toàn bộ
[CV PDF](https://danghoanghuy-portfolio.vercel.app/resume.pdf).

Giữ tên Dang Hoang Huy, chức danh **Software Engineering Student | Software
Developer**, Da Nang, DUT, Engineer's Degree in Software Engineering,
**2023–Present**, **GPA 3.30/4.00**, email và phạm vi kỹ thuật từ README/CV.
Không thu hẹp hồ sơ thành Mobile Developer. Không đưa số điện thoại từ CV
vào repository.

Bổ sung **TOEIC Listening & Reading 795/990, December 2026**;
Listening **410/495**, Reading **385/495** theo thông tin bạn xác nhận và
portfolio. CV xác nhận tổng điểm/tháng thi. CV và portfolio đều ghi FAU,
**Mobile Developer Intern, September 2025–Present**; giữ đúng trạng thái đó,
không tự suy đoán ngày kết thúc. Các nhiệm vụ Flutter, BLoC, UI, navigation,
animation, debugging, testing, documentation, performance đều có trong CV.

Giữ bốn dự án chính và các đóng góp có bằng chứng. News Aggregator xác nhận
đúng URL từ README cũ; ngoài README dự án, đã xem cấu trúc source và các lớp
`ScrapingService`, `SchedulerWorker`, `ArticleDAO`: Jsoup, worker/scheduler,
JDBC/SQL phù hợp với Java Servlet/JSP/MySQL. File Storage được đối chiếu README,
cấu trúc source và `CollaborationService`.

Google Play hiện hiển thị **50K+ Downloads** cho
[VNC Viewer](https://play.google.com/store/apps/details?id=org.termuxstudio.vncviewer),
nên giữ claim và ghi tháng kiểm tra. Không gán Team Lead cho VNC Viewer,
không tải hoặc công khai source độc quyền.

Repository `duyhoang17930/XRecorder` trả về **404** cả ở URL web và GitHub API.
Không suy đoán đã xóa hay chuyển private. Giữ liên kết theo CV kèm nhãn
availability; chuyển liên kết chính sang
[case study 3HRecorder](https://danghoanghuy-portfolio.vercel.app/en/projects/3hrecorder),
đang HTTP 200. Nội dung dự án dựa trên CV/portfolio, không tuyên bố đã audit
source không truy cập được. Smart Trash được giữ gọn để bổ sung bằng chứng
Python/YOLO/Firebase; SafeBite chỉ là liên kết repository phụ, không thêm claim.
Không tìm thấy LinkedIn chính thức trong CV và trang liên hệ nên không thêm.

## D. Xem trước trực quan

Mở trực tiếp **[preview.html](./preview.html)** bằng trình duyệt, không cần build
hay cài thêm gói. Preview chứa HTML được render từ README thật và tải SVG thật.
Theme theo thiết lập sáng/tối của trình duyệt/hệ điều hành. Đây là mô phỏng
styling GitHub, không phải bản sao hoàn toàn của môi trường GitHub.

Sau khi sửa nội dung, có thể tái tạo và chạy server local:

```powershell
Set-Location D:\justinbiahoi05
node tools/build-assets.mjs
python -m pip install markdown-it-py==4.3.0 PyYAML==6.0.4
python tools/preview.py --serve
```

Mở `http://127.0.0.1:8765/docs/preview.html`; Ctrl+C để dừng. Không có Node
dependencies, `npm install`, hay runtime cho profile. Các gói Python chỉ phục
vụ preview/validation. Trong lần triển khai này, chúng được cài vào thư mục
tạm ngoài repository.

Ảnh chụp full page từ Chromium, mỗi ảnh đúng viewport yêu cầu:

- [Desktop 1440px — Dark](./screenshots/1440-dark.jpg)
- [Desktop 1440px — Light](./screenshots/1440-light.jpg)
- [Mobile 390px — Dark](./screenshots/390-dark.jpg)
- [Mobile 390px — Light](./screenshots/390-light.jpg)

Muốn tự chụp lại:

```powershell
python -m pip install playwright Pillow
python tools/preview.py
python tools/capture-preview.py
```

Script tự tìm Chrome/Edge trên Windows. Máy khác có thể đặt biến môi trường
`COSMIC_BROWSER` tới Chromium đã cài, hoặc chạy `python -m playwright install chromium`.
Ảnh contribution bị chặn tải trong capture local vì nhánh `output` chưa tồn
tại; phần ảnh thật và alt vẫn được giữ, không thay bằng graph giả.

## E. GitHub Actions

Tệp: **[.github/workflows/pacman.yml](../.github/workflows/pacman.yml)**.
Default branch `master` đã được xác nhận từ `origin/HEAD`, metadata GitHub và
danh sách nhánh remote. Tại lúc kiểm tra chỉ có `master`, không có workflow
hay nhánh `output` gây xung đột.

| Mục | Cấu hình |
| --- | --- |
| Generator | `abozanona/pacman-contribution-graph@70945878b1118303b37b88060fc7145e1a57d7b1` |
| Publisher | `crazy-max/ghaction-github-pages@df5cc2bfa78282ded844b354faee141f06b41865` — v4 |
| Tài khoản dữ liệu | `justinbiahoi05`; platform GitHub do wrapper upstream cấu hình |
| Lịch | `47 7 * * *` — mỗi ngày 07:47 UTC, **14:47 Asia/Bangkok / Việt Nam** |
| Thủ công | `workflow_dispatch`, chỉ job từ `refs/heads/master` được chạy |
| Tự chạy khi merge | Push vào `master` có thay đổi `.github/workflows/pacman.yml` |
| Quyền | Top-level `permissions: {}`; job chỉ `contents: write` để xuất nhánh |
| Token | Built-in `secrets.GITHUB_TOKEN`; không PAT hay secret bổ sung |
| Output | Nhánh riêng `output`, giữ lịch sử, không force-push |
| Light | `pacman-contribution-graph.svg` |
| Dark | `pacman-contribution-graph-dark.svg` |
| Điều phối | Group `pacman-output`, không hủy run đang chạy, timeout 20 phút |

Không cần checkout; generator tạo `dist/`, publisher dùng temporary repository.
Trước publish, workflow kiểm tra cả hai file tồn tại, có nội dung và parse XML
được. Output commits chỉ ở `output`; push trigger chỉ nhận `master` và đường
dẫn workflow. Kèm `[skip ci]` để tránh kích hoạt ngoài ý muốn. Không có
`pull_request_target`, không sửa repository settings, không bật GitHub Pages.

Đã đọc metadata, wrapper generator, code publisher và cơ chế giữ history/push;
đã xác minh hai SHA bằng GitHub API. Đây không phải audit toàn bộ dependency
tree/bundle. Wrapper generator hiện có analytics/leaderboard gửi **username
công khai và thống kê trò chơi** về dịch vụ của tác giả; không có input opt-out
ở revision đã pin. Chi tiết provenance/license ở [ATTRIBUTION.md](../ATTRIBUTION.md).

**Lần chạy đầu tiên trên GitHub chưa diễn ra.** Sau khi bạn tự push/merge,
workflow mới có thể tạo nhánh và hai SVG. Không có contribution giả được commit
để che trạng thái chưa chạy này.

## F. Kết quả kiểm tra

| Kiểm tra | Kết quả | Bằng chứng / giới hạn |
| --- | --- | --- |
| Git status ban đầu, remote, nhánh mặc định | **PASS** | Working tree sạch; đúng remote; default `master` |
| CLI/schema/fill upstream | **PASS** | Đọc source trước; chạy bốn schema; build dùng official fill engine |
| Markdown và supported HTML | **PASS** | Parse CommonMark + tables, cấu trúc HTML cân bằng |
| Sanitization thực tế của GitHub Markdown API | **PASS** | Giữ 11 source media, cả mobile, reduced motion và light/dark; bạn đã cho phép gửi README cho check này |
| SVG XML / ID / tham chiếu / self-contained | **PASS** | 16 SVG hợp lệ, không script/foreignObject/external asset |
| Asset paths / placeholders | **PASS** | 17 local paths tồn tại, không tên demo hoặc token chưa điền |
| Workflow YAML / pins / permissions / triggers | **PASS** | Kiểm tra cấu hình local; tên output khớp README |
| Desktop 1440px Light & Dark | **PASS** | Ảnh nhúng tải được, không tràn ngang |
| Mobile 390px Light & Dark | **PASS** | Chọn đúng mobile assets, không tràn ngang |
| Text clipping SVG desktop | **PASS** | Bounding boxes; sphere kiểm tra các mốc 0, 11, 22, 33, 43 giây |
| Chuyển động khi nhúng qua img | **PASS** | So sánh RGB pixel ở các thời điểm khác nhau cho cả ba hình |
| Reduced motion | **PASS** | Chọn đúng 6 static variants; không SMIL; ảnh ổn định giữa các frame |
| Nội dung CV/portfolio/README | **PASS** | Giữ số liệu có bằng chứng; không thêm vai trò hoặc metrics suy đoán |
| Portfolio/CV/Play Store/public repositories còn lại | **PASS** | HTTP 200; xem `link-validation.json` |
| Repository XRecorder | **FAIL** | HTTP 404 công khai; đã ghi rõ và có case study thay thế |
| `git diff --check` và source chưa tracked | **PASS** | Không lỗi whitespace; kiểm tra bổ sung toàn bộ source mới, giữ nguyên upstream vendor/license |
| Tái tạo asset | **PASS** | Build lại cho kết quả SHA-256 giống nhau ở cả 16 SVG |
| Workflow execution / graph thật | **NOT RUN** | Không push/dispatch/ghi remote trong nhiệm vụ local này |
| README trên profile thật / GitHub mobile app | **NOT RUN** | Chưa publish; local browser và API rendering không chứng minh toàn bộ giao diện production |

Kết quả machine-readable: [validation.json](./validation.json),
[visual-validation.json](./visual-validation.json),
[animation-validation.json](./animation-validation.json),
[link-validation.json](./link-validation.json),
[github-render-validation.json](./github-render-validation.json).

Có một false negative ở harness so sánh frame ban đầu: alpha channel không
đổi khiến RGBA `getbbox()` không thấy thay đổi màu. Đã xác minh và sửa bằng
chuyển RGB trước khi so sánh, sau đó chạy lại thành công. Bài học kỹ thuật
được ghi trong [docs/ai](./ai/INDEX.md). Không sửa artwork chỉ để làm check qua.

## G. Lệnh triển khai — chỉ tự chạy sau khi duyệt

Các lệnh bên dưới là hướng dẫn từ giai đoạn nghiệm thu local. Yêu cầu tiếp theo
đã cho phép thực hiện phần commit/push feature branch; các bước merge, dispatch
và khôi phục vẫn cần yêu cầu riêng. GitHub CLI `gh` chưa có sẵn trong môi trường
đã kiểm tra; cần cài và đăng nhập nếu dùng các lệnh `gh`.

**1. Review local và kiểm tra lại:**

```powershell
Set-Location D:\justinbiahoi05
git branch --show-current
git status --short
git diff -- README.md
Get-ChildItem assets,docs,tools,.github,licenses -Recurse -File
git diff --no-index -- NUL .github/workflows/pacman.yml
node tools/build-assets.mjs
python tools/preview.py
python tools/validate.py
git diff --check
```

`git diff --no-index` trả exit code 1 khi có khác biệt là bình thường.
Để xem preview đã build, mở `docs/preview.html`.

**2. Commit và push feature branch, sau khi đã duyệt:**

```powershell
git switch cosmic-engineer-profile
git add README.md .gitattributes ATTRIBUTION.md assets .github/workflows/pacman.yml licenses tools docs
git diff --cached --stat
git diff --cached --check
git commit -m "Redesign GitHub profile as Cosmic Engineer"
git push -u origin cosmic-engineer-profile
```

**3. Xem README feature branch trên GitHub, tạo PR và merge:**

```powershell
Start-Process "https://github.com/justinbiahoi05/justinbiahoi05/tree/cosmic-engineer-profile#readme"
gh auth login
gh pr create --repo justinbiahoi05/justinbiahoi05 --base master --head cosmic-engineer-profile --title "Redesign profile as Cosmic Engineer" --body "Integrate the four original templates, accessible profile content, responsive SVG assets, and a pinned daily Pac-Man workflow. Local validation and screenshots are documented in docs/IMPLEMENTATION_REPORT.vi.md."
gh pr view cosmic-engineer-profile --repo justinbiahoi05/justinbiahoi05 --web
gh pr merge cosmic-engineer-profile --repo justinbiahoi05/justinbiahoi05 --merge
```

Ảnh Pac-Man có thể còn thiếu ở feature branch vì workflow cố ý không publish
từ nhánh đó. Chỉ merge sau khi bạn đã review. Không cần bật GitHub Pages.

**4. Chạy thủ công sau khi workflow đã nằm trên master:**

```powershell
gh workflow run pacman.yml --repo justinbiahoi05/justinbiahoi05 --ref master
gh run list --repo justinbiahoi05/justinbiahoi05 --workflow pacman.yml --limit 5
$pacmanRun = gh run list --repo justinbiahoi05/justinbiahoi05 --workflow pacman.yml --limit 1 --json databaseId --jq '.[0].databaseId'
gh run watch $pacmanRun --repo justinbiahoi05/justinbiahoi05 --exit-status
```

Push merge có thể đã tự kích hoạt một run; không nhất thiết dispatch thêm nếu
run đó đang chạy. GitHub Actions có thể chạy schedule trễ hoặc tự vô hiệu hóa
schedule của repository public ít hoạt động; xem trạng thái trong tab Actions
nếu lâu ngày không cập nhật. Nếu policy tổ chức chặn action hoặc token write,
cần chủ repository kiểm tra policy; không thêm PAT để lách policy.

**5. Xác minh hai output và profile thật:**

```powershell
git ls-remote --heads origin output
gh api repos/justinbiahoi05/justinbiahoi05/contents/pacman-contribution-graph.svg?ref=output --jq '.download_url'
gh api repos/justinbiahoi05/justinbiahoi05/contents/pacman-contribution-graph-dark.svg?ref=output --jq '.download_url'
Start-Process "https://raw.githubusercontent.com/justinbiahoi05/justinbiahoi05/output/pacman-contribution-graph.svg"
Start-Process "https://raw.githubusercontent.com/justinbiahoi05/justinbiahoi05/output/pacman-contribution-graph-dark.svg"
Start-Process "https://github.com/justinbiahoi05"
```

Kiểm tra theme sáng/tối và GitHub mobile app. Image proxy có thể cần thời gian
để hết cache sau lần tạo file đầu tiên.

**6. Khôi phục profile trước redesign nếu cần sau khi đã merge:**

Quy trình dưới đây giả định bạn đã dùng `gh pr merge --merge` như bước 3,
vì revert merge commit cần chỉ định mainline parent. Không reset/force-push.

```powershell
git fetch origin
git switch -c restore-profile-before-cosmic origin/master
$cosmicMerge = gh pr list --repo justinbiahoi05/justinbiahoi05 --state merged --head cosmic-engineer-profile --base master --limit 1 --json mergeCommit --jq '.[0].mergeCommit.oid'
if ([string]::IsNullOrWhiteSpace($cosmicMerge)) { throw "Merge commit not found" }
git revert -m 1 $cosmicMerge
git push -u origin restore-profile-before-cosmic
gh pr create --repo justinbiahoi05/justinbiahoi05 --base master --head restore-profile-before-cosmic --title "Restore profile before Cosmic Engineer" --body "Revert the Cosmic Engineer merge while preserving repository history."
gh pr merge restore-profile-before-cosmic --repo justinbiahoi05/justinbiahoi05 --merge
```

Revert có thể cần giải quyết conflict nếu các phần đó đã thay đổi sau redesign. Nó sẽ bỏ workflow
khỏi master nên lịch không còn được định nghĩa; không tự xóa nhánh output.

## H. Các điểm còn lại và giới hạn

- Cần **lần chạy GitHub Actions thành công đầu tiên** để có graph thật.
- XRecorder trả 404 công khai. Bạn có thể cập nhật URL khi repository hoạt
  động trở lại; case study vẫn truy cập được.
- Không thể tự nhúng CSS tùy ý, JS, hover interaction hay layout website vào
  README. Panel được tạo bằng SVG, thông tin quan trọng bằng Markdown/HTML.
- GitHub Markdown API đã giữ các media query sau khi bạn cho phép kiểm tra;
  kết quả này không thay thế việc xem profile trên GitHub và mobile app.
- SMIL/filters có thể đứng yên trên client không hỗ trợ; layout tĩnh vẫn đọc
  được. Ba template chính có static variants cho reduced motion. Pac-Man
  upstream không có static/reduced-motion output riêng, nên phần đó còn chuyển
  động; liên kết contribution calendar luôn có bên ngoài ảnh.
- Màu nhạt/đậm của Pac-Man theo upstream; README dùng `picture` chọn đúng file.
  Action không cung cấp bảng màu cosmic hoặc reduced-motion input ở revision này.
- Số download và trạng thái công việc là snapshot của nguồn đã kiểm tra;
  cần cập nhật khi CV/Google Play thay đổi. Không có fake activity hay skill score.
- SHA pin giúp cố định code action nhưng không tương đương audit đầy đủ mọi
  dependency. Generator có analytics đã mô tả ở mục E và ATTRIBUTION.
