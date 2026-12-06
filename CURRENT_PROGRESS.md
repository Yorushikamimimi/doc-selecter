# 当前进度

更新日期：2026-12-06（第二轮反馈：预览页回首页、完全重复放进「重复文件」、Token 图片误判已修并推送，本地已重装）。

## 当前状态：v0.2.0 公开预览版已发布（2026-11-03，tag 指向 166872a）：网页界面、长期操作记录、分类细化与三个提示

- **历史下载（v0.1.0；当前下载见 README）**：[v0.1.0 Release](https://github.com/Yorushikamimimi/doc-selecter/releases/tag/v0.1.0)，提供arm64 DMG、SHA256SUMS、构建清单与说明。App自带CPython3.12.15／Tcl与Tk9.0.4，不需另装Python。未替换原已安装App；新的分发成品尚待本人体验，不能写为Tian验收通过。
- **历史版本（v0.1.0）**：实现提交 `472551b29690f4f3d9d93b89dad296e95f163845` 已推送main，注释tag v0.1.0精确指向该提交，GitHub标记prerelease、非draft。README下载入口和本条发布记录随文档另行提交；实际最新HEAD以Git为准。公开维护仅在doc-selecter，不同步扩展旧private项目。
- **独立验证**：主控最终后台449项failure/error/skip=0，总642 ID、193 GUI未运行；原625 ID、旧断言和37份兼容夹具保留。22当前模块与两入口直接核对实际冻结字节码，148模块与验证副本等价。5 Mach-O arm64、12内部链接、许可／签名／清单hash正常；无外部Python依赖的未插桩启动、搬迁、LaunchServices、DMG挂载复制启动通过。
- **往返与生命周期**：独立本地钩子冻结副本三人工文件双取消、移动／撤销、原名位置／五身份／字节、日志healthy及计划／确认不可变通过。1.5秒I/O期间约208.6ms关闭、心跳21.1ms、后台自然结束。不是用户原生点击证明。未访问真实Downloads／状态／备份或操作用户安装App／窗口。
- **发布核对**：Release四附件从GitHub重新下载，与本地主控验证最终材料逐字一致；SHA256SUMS及GitHub各附件digest匹配。DMG SHA256为cecc6256ddbbebf19cc1e1511bf79e5081e8f36858c082413ca569e849b3ffa4。最终材料在忽略目录build/release.noindex/preview-0.1.0-release-text-144f；原始主控证据本地保留，不随公开附件上传。
- **本人首次启动（2026-10-30）**：Tian从GitHub网页下载DMG，复制到桌面（未放入应用程序、未替换旧App），首次双击被Gatekeeper以“无法验证开发者”拦截，经「隐私与安全性」对该App点「仍要打开」后正常启动到首屏（来源未选）。据本人口述及首屏截图；DMG校验和未由本人核对，整理／撤销等功能尚未试用，不是验收通过。
- **支持边界**：仅Apple Silicon arm64，最低构建声明11.0、实测只有macOS27.0（26A428）；网络下载后会被Gatekeeper拦截、需本人逐App放行（见上条），无其他Mac／旧系统或本人成品验收证明。ad-hoc及资源封印，无Developer ID／公证，不绕过系统安全设置；名称启发式、外部竞态及条件撤销限制继续保留。
- **Tk界面改版（2026-10-30，已被路线B取代，作为 `--tk` 备用）**：Tian试用反馈①选文件夹后自动载入只预览未整理的旧方案并红字报“失效”②界面不好看。已改：只自动恢复已整理／需检查的方案（`gui_session.latest_restorable_plan`＋tests/test_plan_restore.py）；方向B左右分栏版（外派实施）＋主控文案修正与精修（自动预览、短确认框、去完成弹窗、固定安全底栏）。后台455、Tk GUI176过（主控在沙盒集中跑）。Tian走查：大体可以，但按钮灰底块仍在（Aqua下ttk不认样式背景色）、缺动态感。2026-10-31 随路线B一并提交。
- **路线B（2026-10-30外派交付，主控已审）**：定稿稿 build/design/ui-motion-approved-2026-10-30.html，提示词 build/handoff/route-b-executor-prompt.md，执行者材料 /private/tmp/docsel-route-b-avl1a6ag/（交付报告.md、38张截图、录屏、DMG）。新增 ui_controller.py、webui.py、webui/ 三个资源、2个后台测试文件，Tk 留作 `--tk`／`DOCSELECTER_UI=tk` 备用。主控抽查：14个禁区文件与README零改动；organize 要求 confirmed＋当前 plan_hash 并在 Python 重核保存方案；网页无 innerHTML、无外部URL、有CSP（为桥保留 unsafe-eval）；主控自跑后台 485 过；3个依赖哈希与PyPI对上。界面审查：主流程（预览／确认／完成／深色／最小窗口）接近定稿；必须修：①②（格式徽标、左下跳过行）主控已按定稿稿改在 webui/app.js、app.css，后台485过，未重拍截图 ③跳过原因／详情／操作记录三个面板粗糙（原生三角、橙色双线焦点框、按钮无间距、整段绝对路径）。执行者自报一次误启动未继承测试目录，默认支持目录可能被创建或访问，影响未核实。
- **未证明**：录屏动效节奏主控未逐帧看；系统减少动态效果、真实数据、其他Mac、公证；误启动的实际影响。
- **三个面板（2026-10-31 主控实现）**：按已认可稿 build/design/panels-draft-2026-10-30.html 改 webui/app.js、app.css：跳过原因／详情／操作记录改为右侧抽屉（分组卡片、短路径＋悬停全路径、可展开明细行、分段切换、时间线）；确认框仍走顶部 sheet；「恢复和检查」只在需检查的版本出现；原始记录收进自绘展开项。验证：后台485过；ego-browser Space 67 用假数据页看过浅色／深色、三个面板、从抽屉进确认框与Esc关闭；修了抽屉在屏外时聚焦导致主区横向滚动。与稿差异：隐藏和临时文件按扫描原因分组显示，没有合并成一组。
- **Tian走查（2026-10-31）**：主控用临时沙盒 /private/tmp/docsel-walk-kdT9uF（虚构文件，状态写在沙盒内）从源码启动网页版，Tian亲手走查后答复「都可以」，即路线B界面含①②与三个面板通过本人走查。
- **提交（2026-10-31）**：经Tian授权，按Tk改版／网页界面与打包／文档三组提交（86fcbe1、b55157b、6508862），已推送 main。
- **本地新包（2026-10-31）**：Tian发现已装App仍是v0.1.0旧界面（新界面只在源码）。主控用原隔离构建环境从 016ea85 构建到忽略目录 build/release.noindex/local-webui-20261031-016ea85（App＋DMG，版本号仍写0.1.0）。验证：codesign深度严格校验过、包内三个网页资源与源码逐字一致、含pywebview；未启动、未安装、未替换已装App。之后Tian自己双击打开并在真实Downloads实操整理88个文件，反馈没发现问题。
- **长期操作记录（2026-10-31 主控实现，Tian装新包实看后验收通过）**：按已认可稿改 ui_controller.py（get_history 新增 past：读状态目录里已整理过的方案，按时间新到旧，只读、无撤销凭证；get_history(字符串ref) 看旧明细）、webui/app.js、app.css（「这次打开」＋「更早 · 只能查看」，按天分组、30天外按月、显示更早、这个文件夹／所有文件夹）。验证：新增2项测试，后台487过；临时沙盒造3次真实整理（含一次撤销），在 ego-browser 用真实数据看了列表、显示更早、切所有文件夹、深色明细。修了同一秒内两次整理排序不稳的问题。新本地包 build/release.noindex/local-history-20261031（签名校验过，包内资源与源码一致），Tian已拖进「应用程序」（核对代码与源码一致）。构建产物统一放 build/release.noindex（聚焦搜索不索引），以后本地打包用 --output-dir 指到这里。经Tian授权单独提交 75b9e6f，已推送。
- **分类细化＋三个提示（2026-10-31）**：效果稿 build/design/classify-draft-2026-10-31.html 获Tian认可，外派Codex实现（提示词 build/handoff/classify-executor-prompt.md；中途批准仅 plan_hash.project_operation 纳入可选 subfolder 字段）。新 RULES_VERSION milestone6-finer-subfolders-r1，字段 subfolder；旧 schema2／schema3 计划可撤销恢复、不能新移动；三个提示只在显示时算。主控验收（据Codex报告＋抽查）：6个安全底层与旧夹具未改；自跑后台505过；临时沙盒真实整理21个人工文件到全部新子文件夹并撤销全部回位；网页无innerHTML，看了执行者无头截图（浅色、类别说明、900宽）。Tian定放行微信时间戳：主控在 rules.py 只对「微信图片_20+12位」「mmexport1+12位」两个精确前缀免长数字检查（旧规则不变，其余敏感检查照旧），新增1项测试，后台506过。可以修（未修）：递归文件的灰字依据也写子文件夹名；旧安装包天数因秒截断可能少1天；归档剩余项目未对解码名做敏感筛查。新本地包 build/release.noindex/local-classify-20261031（签名过，包内源码与网页资源和工作区一致），Tian装上后答复验收通过；其截图实为上次88个文件按旧规则的整理结果（网页编码名提示在真实文件上生效），新子文件夹在真实Downloads的整理尚未实看，沙盒已验证。经授权提交 32404ce、2207928，连同 75b9e6f 已推送 main。
- **v0.2.0 使用反馈（2026-12-05，Claude 主控）**：Tian 用 v0.2.0 整理真实 Downloads，150 个文件里 149 个与按规则预判逐个一致；1 个同名跳过，另一份与已有文件逐字节相同。下面的改动已提交并推送（696fab7），已打本地包装机，未发版。
  - 已实现（Tian 确认效果稿后自做，未外派）：①打开 App 和点「完成」后回到干净首页，只显示现在能整理多少、按类别分布，底部一条「上次整理」可查看／撤销；②名字像私人资料的普通文件挪进 `下载分类/私密文件/`，界面只显示“N 个私密文件”不显示名字，名字只存本机操作记录；隐藏文件、未下完的文件、文件夹、链接仍不动；③同名冲突时逐字节比内容（只读、不跟链接、超 512MB 不比），相同标「完全重复 · 未移动」，不删不挪；④Token 夹在中文里不再算敏感，「交易明细」「账户明细」算私密；⑤点侧栏外关闭。规则升 `milestone7-private-folder-r1`，旧 r2 计划照旧可核验、撤销。
  - 验证：后台 556 项过（新增 tests/test_home_private_dup.py 9 项）；用真实 Controller 状态在临时沙盒渲染正式网页，ego 截图核对首页、预览、完成、再打开、跳过侧栏，与效果稿一致；Tian 在临时沙盒里用固定版隔离环境开真实 pywebview 窗口看过，答复没问题。
  - 与效果稿的差别：不做「显示名字」按钮（界面里永远不出现私密文件名）；完全重复不单列「在访达中显示」；首页「查看」打开详情、「恢复和检查」打开操作记录；以 Token 开头的名字（如 Token用量.png）仍算私密。
  - 本地新包（2026-12-06）：固定版隔离环境从 8e987a0 构建到忽略目录 `build/release.noindex/local-homeprivate-20261206-8e987a0`（仅 App，版本号仍写 0.2.0）；包审计、codesign 深度严格校验过，包内 24 个模块与三个网页资源与提交逐字一致。经 Tian 同意：主控用系统正常退出关掉旧版，旧版挪进废纸篓（可放回），新版放进 /Applications 并校验签名。新版未由主控启动，状态目录与旧版共用。
  - 清理：沙盒窗口、8791 预览服务、ego 空间、/private/tmp/docsel-* 沙盒和临时构建环境都已关或删。
  - 未证明：Tk 备用界面的弹窗测试未跑；新版装机后未启动、真实 Downloads 上未用新版整理。README「安全与限制」已经 Tian 同意改成新行为（私密文件、完全重复），并注明 v0.2.0 安装包仍是旧做法；已提交推送。
- **新版实用第二轮反馈（2026-12-06，Claude 主控）**：Tian 用新装的 App 整理真实 Downloads 后提了三点，均已实现。
  - 已实现（效果稿 `build/design/preview-home-dupfolder-draft-2026-12-06.html` 经 Tian 认可后自做）：①预览页标题左边「‹ 首页」，只回首页不动文件；②和「整理到」里同名文件逐字节相同的非私密文件改放 `下载分类/重复文件/<相对路径>`（操作带可选 `duplicate: true`，纳入计划指纹；确认前、绑定校验、目录身份、执行前都按新去向核对，执行前再比一次内容，不同就跳过）；侧栏可勾掉「重复文件」恢复旧的跳过做法；撤销照常；③私密行不再弹空的「原名：」提示。
  - Token 图片没整理的根因：扫描时文件名还会过「文件夹敏感词」一关，那里见 token 就拦，上一轮只改了文件规则。现在文件夹规则同样放过两侧紧贴中文的 token（旧 r5 规则不变）。规则版本未升。
  - 验证：后台 562 项过（tests/test_home_private_dup.py 改 1 项、新增 7 项）；临时沙盒（虚构文件）用固定版环境开了真实 pywebview 窗口，进程正常但截不到这个无包名 Python 窗口，所以改用真实 Controller＋正式网页文件在 ego 里点完首页、预览、勾掉／勾回重复文件、整理、结果页、跳过面板、完成回首页、预览回首页，并核对沙盒文件实际去向；点检中发现完全重复行的「整理到」仍显示原类别，已修。
  - 提交推送：`f30067a`（feat）已推送 main，收口文档另提一笔。
  - 本地新包：固定版隔离环境从 f30067a 构建到忽略目录 `build/release.noindex/local-dupfolder-20261206-f30067a`（仅 App，版本号仍写 0.2.0）；包审计、codesign 深度严格校验过，24 个模块与 3 个网页资源与提交一致。按 Tian 本轮授权：系统正常退出旧版、旧版挪进废纸篓（可放回）、新版装进 /Applications 并校验签名。新版未由主控启动。
  - 清理：真窗口、点检服务（127.0.0.1:8793）、ego 空间、/private/tmp/docsel-* 沙盒、临时构建环境都已关或删。
  - 未证明：没在 WKWebView 真窗口里截到画面（改用 ego 点检真实页面）；Tk 备用界面弹窗测试未跑；新版未在真实 Downloads 上用过。
  - 停点（2026-12-06 收口）：在做什么｜第二轮反馈修改已完成。做到哪一步｜实现、点检、提交推送、本地重装都完成。下一步｜Tian 用新版再整理真实 Downloads（Token 图片应进「图片截图/其他图片」，录用通知书应进「重复文件」）；是否发 v0.2.1 待定。已拍板未落库｜无。未提交改动｜无。别碰的｜下划线旧目录 doc_selecter、8765 端口进程、Downloads 里的 recovery codes 文件。
- **下一步（2026-11-03 收口，Tian 定）**：v0.2.0 是一个里程碑，先用一段时间，有问题再提，不主动开新功能。待验证：在真实 Downloads 上看新规则的预览；剩余归档的人工验收；干净 Mac 和 Gatekeeper。下面是本轮完成的记录：①入口清理已完成（2026-11-03，经Tian授权外派，主控复核）：桌面 v0.1.0 和旧存档 doc_selecter/build/macos 下3个早期构建已挪进废纸篓（可放回，清空由Tian自己做），聚焦搜索只剩 /Applications 那份，其修改时间未变；本项目构建产物在 build/release.noindex。②三个小毛病已修（2026-11-03，外派执行，主控验收；未提交）：递归文件依据只写到大类；安装包天数统一整秒计算；归档剩余项目对解码名做敏感筛查。规则升 milestone6-finer-subfolders-r2，剩余归档升 milestone5-remaining-archive-r2；对应 r1 旧计划可查看、撤销、恢复，不能新移动。新增 tests/test_small_fixes.py，主控自跑后台515过；临时沙盒真实整理并撤销通过，解码后为敏感名的文件被排除。未证明：未打包，界面未实看。③新本地包 build/release.noindex/local-smallfix-20261103-0e2e4f5（含 0e2e4f5，签名与 audit_macos_bundle 通过，包内规则 r2、网页资源与工作区一致；Tian 未装未看）。v0.2.0 发布检查（2026-11-03，HOLD）：v0.1.0 以来 10 个提交身份规范、无凭证或个人信息（仅虚构测试号码）；本地包无本机路径，许可文件齐；仓库无 Actions、issue、PR。已提交：版本号 0.2.0（__init__、runtime-macos-arm64.json、test_distributable），发布说明模板写新功能，并如实写明子文件夹细分在真实下载目录上未实看；后台515过。Tian 装新包后能打开，但截图仍是旧规则的88个文件结果，新规则未实看。README 已经 Tian 授权更新到 v0.2.0（下载链接要等 Release 发出才能打开，推送和发布须一次做完）。正式候选包 build/release.noindex/candidate-0.2.0-166872a（2026-11-03，用 166872a 构建）：SHA256SUMS 三项校验通过；DMG 只读挂载核对过，内含 App、Applications 链接和使用说明，App 版本 0.2.0，签名和包审计通过；DMG、清单、说明里都没有本机路径或个人信息。发布检查结论 READY。经 Tian 授权一次完成：推送 main，推送附注 tag v0.2.0，发布 Release（Pre-release，4 个附件与 v0.1.0 相同）。不登录核对：Release 页和 SHA256SUMS 返回 200，下载的 DMG 哈希与本地 d780b15f… 一致。未证明：干净 Mac 和下载隔离体验；真实下载目录上的子文件夹整理未实看。新旧 App 共用状态目录，勿同时打开。
- **Intel Mac 版（2026-11-03，Tian 定：主控检验通过即可，不再详细验证；已验证，实现9a0d917已随main推送，安装包未发布）**：新增 packaging/runtime-macos-x86_64.json（同一 PBS 20261013／CPython 3.12.15 的 x86_64 运行时，哈希与官方 SHA256SUMS 对上；许可文件与 arm64 逐字相同；依赖包都是 universal2，哈希不变）；准备／构建／审查脚本加 `--arch x86_64`（默认仍 arm64），在 Rosetta 下构建时 lipo 等 arm64-only 开发工具经 `arch -arm64` 原生调用。最低系统声明 10.15（包内 libpython 要求）。验证：后台 520 项在 arm64 与 x86_64（Rosetta）下都过；候选 build/release.noindex/candidate-0.2.0-x86_64-884f6bc-dirty-3 全部 Mach-O 单一 x86_64、签名与包审计过、无本机路径，DMG b209280d…；x86_64 运行时下沙盒命令行整理 4 个文件并撤销全部回位；arm64 回归构建与审计通过。冻结 App 经 Tian 同意在沙盒跑隐藏自检（--diagnose）：Rosetta 下进入主循环、窗口未显示、来源未选、Tcl/Tk 9.0.4、自动退出。未证明：网页界面未在 x86_64 冻结包里启动；真实 Intel Mac、10.15～14 旧系统未测。状态纠正（2026-11-05，Codex／人生俯瞰主控）：仅按Git修正提交／推送文字，未重跑构建或测试。待办：README 下载区／构建说明加 Intel 版、发布方式（补进 v0.2.0 或发 v0.2.1）均待 Tian 定。
- **Windows 版（2026-11-04，Codex／doc-selecter 临时开发；Tian 决定本阶段收口，Windows 开发暂停；实现 c0cd8ee、验证交接 60bc054 已推送，无签名 ZIP 已交付）**：新 agent／Claude 接手先读 AGENTS.md → 本条 → README.md，再核对 git status、git log 与相关代码；工作目录必须为连字符 doc-selecter，旧下划线目录不碰。本文件是唯一当前进度。README 仍描述 macOS 正式分发，Windows 支持范围与限制以本条及 docs/Windows内测.md 为准，不能据 README 恢复 Windows 开发或误称已正式发布。`docs/Windows内测.md` 与 `packaging/THIRD_PARTY_WINDOWS.md` 仅为使用／验收／许可说明，不是另一个进度入口。
  - **已定方案与授权**：Tian 已确认 Windows 11 原生 x64、本地 NTFS、首版限制、无签名 onedir ZIP；缺 WebView2 时提示自行安装并可选 Tk。本批源码／进度的 commit 与 push、手动 GitHub Actions、失败修复和重跑授权已执行完毕；2026-11-04 Tian 再次授权本次收口文档提交／推送与主控通知。后续新增开发、CI 重跑、提交／推送不自动沿用本轮授权；等待本人明确新任务。不发 Release，README 主体未授权修改，原生 GUI 另需授权。这些已定选型不需重问。`build/handoff/windows-codex-prompt.md` 是本地初始讨论提示，不入库；其“第一轮不改代码／Intel 未提交”已被后续授权和 Git 更新。
  - **安全实现与限制**：独立 Windows 后端用父句柄＋单段名称 NtCreateFile、防重解析点、持有不共享 DELETE 的祖先目录句柄；NtSetInformationFile(FileRenameInformation) 绑定源和目标目录句柄且不覆盖，核对卷序列号／128 位 File ID／大小／修改时间／类型。LockFileEx 分别处理单实例与操作锁；LocalAppData 存状态，核验状态目录所有者和 ACL，OWNER RIGHTS 仅按可信实际所有者解释。复用预览→确认→日志→条件撤销／恢复，平台标记参与哈希、拒绝异平台计划；不退回复制后删除或不安全路径移动，不读用户文件正文。首版禁用空目录／剩余项归档；拒绝重解析点、网络盘、大小写敏感目录、短路径别名与不支持的名称／长路径，跳过快捷方式和云端属性项。已知云同步目录保守拒绝，任意自定义同步目录不能可靠识别，均不属支持范围。文件日志刷盘失败即停；Windows 目录刷盘未证明，不承诺断电／内核崩溃持久性。共享模块只在 Windows 分支接入适配层，不全局替换 os，Darwin 原语保留。
  - **文件范围**：共享接入为 `doc_selecter/{app_startup,atomic_move,config,directory_archive,executor,gui,gui_source,journal,locking,plan_hash,planner,remaining_archive,scanner,snapshot,ui_controller,undo,webui}.py` 与 `doc_selecter/webui/app.js`；独立后端为 `doc_selecter/windows/{__init__,app,io,locking,move,native,paths,policy,smoke}.py`。早期交接所列顶层 platform_fs／platform_lock／windows_*.py 当前不存在；采用子包保留 macOS 顶层模块打包白名单。其余为 `.github/workflows/windows-preview.yml`、`packaging/{requirements-windows-build.txt,runtime-windows-x86_64.json,windows_entry.py,windows_runtime.py,THIRD_PARTY_WINDOWS.md}`、`scripts/{prepare_windows_build,build_windows_distributable,test_windows_background,windows_sandbox}.py`、`tests/{test_windows_policy,windows_native_checks}.py`、`docs/Windows内测.md`、`.gitattributes`；22 份补充许可位于 `packaging/licenses/LICENSE.{pythonnet,clr-loader}.txt`、`LICENSE.WebView2.md` 与 `windows-runtime/` 的 19 份原文。构建产物和原始测试材料只在忽略目录／人工临时根，不能提交。
  - **已验证：macOS 27.0 arm64／Python 3.12.13**：最新实际命令 `python3.12 -B scripts/test_background.py`，547 项通过（原有 520＋新增 27），failure/error/skip=0；200 项 GUI 未运行。系统 python3 为 3.9.6，使用已有 3.12，未安装或改全局环境。沙盒注入 DOCSELECTER_TEST_ROOT，TMPDIR 位于 /private/tmp；未访问真实 Downloads／用户状态、旧下划线仓库或个人档案库。Windows 策略／模拟测试在 macOS 上通过不代表原生运行。另验证过不含 Windows 子包的 macOS 独立导入及冻结入口异常处理模拟。自有源码 diff 检查通过；上游 LICENSE.libX11.txt 末尾空行提示原样保留，22 份许可 Git blob 与来源锁 SHA256 一致。
  - **已验证：Windows Server 2025 build 26100／CPython 3.12.15 x64**：[第八次 Actions 41671347879](https://github.com/Yorushikamimimi/doc-selecter/actions/runs/41671347879)，源码 `c0cd8ee34c27da8b4491f65cddf591084df3e5ea`，专用后台 41 项全过、failure/error/skip=0（27 项策略／模拟＋14 项原生）。100 个假文件的只读预览、移动 100、撤销 100、原位字节及身份回位、目标消失、两日志 healthy 通过；同名竞态／大小写冲突、源替换、真实共享占用跳过、父目录防替换、junction 拒绝、锁互斥、取消确认、移动前后进程退出恢复和日志失败停止均通过。冻结 exe 又独立完成相同 100 文件往返，应用模块和 Tk 扩展来源在包内，未弹窗。源码后台步骤约 328 秒，冻结阶段约 334 秒，不代表用户机器性能；自检上限 900 秒，断言未减。实际运行 `scripts/prepare_windows_build.py --output-dir build/windows-env`、固定解释器下 `scripts/test_windows_background.py --receipt build/windows-checks.json` 与 `scripts/build_windows_distributable.py --output-dir build/windows-candidate --test-receipt build/windows-checks.json`，均带 `-B`；完整命令见手动工作流。
  - **CI 修复与当前构建**：首次实现 `47b6ce6`；随后提交 `538fa2c`（UTF-8 和脱敏错误摘要）、`2408ea5`（人工临时目录完整路径）、`df7c54c`（仅新建私有人工根）、`8ebce0a`（核验实际所有者并识别 CPython 临时目录的 OWNER RIGHTS；更正先前“继承权限宽松”的初判）、`e0b2af1`（原生句柄重命名和缓冲区）、`265af50`（用真实读取句柄模拟占用，先断言错误码 32；调整自检时限）。第七次后台全过后构建因 pythonnet wheel 缺许可而停止；`c0cd8ee` 补齐同版本源码包许可和 Windows PBS 原始许可，锁定来源／成员／哈希、防换行转换，并排除不用的 x86 互操作 DLL。第八次准备、后台、冻结构建／审查、上传全部成功。PyInstaller 静态扫描报告忽略 Darwin 分支的 libSystem 路径；GitHub 报固定 Actions 原标 Node 20、实际强制 Node 24，未导致失败，后续维护再评估锁版本。
  - **产物与下载复核**：[Actions 内测附件](https://github.com/Yorushikamimimi/doc-selecter/actions/runs/41671347879/artifacts/13249810618)，名称 `doc-selecter-windows-x86_64-unsigned-preview`，仅含 ZIP、SHA256SUMS、脱敏构建清单，保留 7 天，预计北京时间 2026-11-11 00:21:59 到期；不发 Release、不上传原始状态／日志／测试文件清单／截图。内层 ZIP `doc-selecter-0.2.0-windows-preview.1-windows-x86_64.zip` 为 15,240,882 字节，SHA256 `00ac3b5ccc33d4fdc9c3f417125a63f71c77543aef563e05f4a1098b8ac50be9`。已在 macOS 通过连接器及 `gh api repos/Yorushikamimimi/doc-selecter/actions/artifacts/13249810618/zip` 重新下载：外层 SHA256 与 GitHub digest 一致，SHA256SUMS 两项均匹配，ZIP 全部 1,075 文件的名称／大小／哈希与清单一致，运行时锁一致，冻结记录为 moved=100／restored=100／journals_healthy=true／gui_tested=false／frozen=true。38 个源码 hash 因 Windows checkout 的 CRLF 与 macOS LF 初次直接比较不一致，按 Windows 换行逐项重算后全部匹配，未改源码消除差异；许可仍按原文字节核对。本地副本在忽略目录 `build/release.noindex/windows-preview-ci41671347879/`，未在 Mac 执行 Windows exe。附件到期不自动续期或重跑；先核对本地忽略目录是否仍有副本与 SHA256SUMS，缺失则明确记录原始产物不可用。重新构建需本人新任务／授权，并使用新输出目录，不覆盖旧材料。
  - **未证明与下一步**：本轮授权的提交／推送、Server 后台、冻结验证和 ZIP 构建已完成；Tian 明确“Windows 版本先这样”，目前没有待自动执行任务。不要自行继续开发、跑 CI、弹窗验收或发布。将来收到 Windows 体验／问题反馈后，再在独立人工目录复现；原生 GUI 验证先获授权。Windows 11 人工验收、WebView2／Tk 原生窗口、干净机器／不同缩放、真实双卷跨卷拒绝、Defender／SmartScreen 与断电行为均未证明。GitHub windows-2025 是 Server runner，不能将 CI 通过写成 Windows 11 验收；无签名不保证无拦截，不关闭或绕过系统防护。
  - **Git 与归属**：Windows 首次提交 `47b6ce6`，当前实现及修复已正常推送至 `c0cd8ee`；作者和提交者均为 Yorushikamimimi <209865152+Yorushikamimimi@users.noreply.github.com>，无 AI 联署、无强推／改历史。原 Intel 六文件提交 `9a0d917` 作为现有祖先随正常 main 推送保留；Intel 五个源码／测试／运行时锁文件相对该提交无差异，上方Intel提交／推送文字已于2026-11-05按Git纠正，原验证与发布边界保留。本地 v0.2.0 tag 仍指向 `166872a`。首次验证交接提交为 `60bc054`；本次仅在本条明确收口／停点，收口提交 hash 以 Git 为准；仅明确路径暂存，收尾检查未发现他人未提交改动；未发 Release、未运行可见 GUI。

2026-11-04｜Codex／doc-selecter 临时开发｜Tian 决定 Windows 阶段收口、等待新任务；实现 c0cd8ee 与验证交接 60bc054 已推送，Server 41 项／冻结 100 文件往返／macOS 547 项通过；无签名 ZIP 已下载复核，未发 Release，Windows 11 人工验收未完成。

### 主控发布保存记录（2026-10-15）

实现32个明确路径提交、正常推送与注释tag；不强推、不带私有历史、用户材料或本机配置。仓库保持Public／MIT，author／committer规定身份、无AI联署；远端最终身份核对与文档提交结果以Git为准。上游原样许可证含空白行格式告警，保留原文字节，没有修改许可来消除告警；自有源码／文档差异及语法检查通过。详细独立证据与失败诊断仅本地保存，临时路径可能失效，不能据历史记录宣称当前文件现场。Vault概况／周日志仅提炼正式发布及待本人验收状态，不提交Vault。

## 候选实施与验证历史（2026-10-15）

以下候选“未提交／未发布”等是对应记录时状态，当前状态见顶部。

## 下一阶段：自包含macOS App与DMG分发（2026-10-15，主控程序化复验通过，待最终产物核对后发布）

- 用户通过人生俯瞰明确交由本项目主控组织：执行Agent实施，主控独立核验后发布并交用户体验。目标是无需用户安装Python的App、DMG、GitHub Release及README下载入口，保留图标与现有安全契约。
- 主控已独立核对公开仓库为Public／MIT／main，当前远端及HEAD均c92c0fde983d7849820c28ce669b47a5e4f23bc8，Releases数量0；接手时打包源码绑定外部Python、尚无自包含版本；此为实施前基线。上方新任务不改变下方公开快照的历史验证结果。
- 唯一维护工作区 `/Users/yang/Workspace/SelfProject/doc-selecter`，Python包仍doc_selecter；原下划线私有工作区及其本地指路改动保留，不同步维护功能、不推旧private origin。命令必须显式指定公开工作目录。
- 本任务授权必要源码／文档、隔离依赖构建及人工材料验证、公开项目commit／push、DMG及Release发布；执行侧先交候选App／DMG／校验和与证据，主控独立核验通过后才进入正式发布。此时不创建正式Release或正式标签，不添加虚构下载链接。
- 实施前先核对成熟冻结方案、Python／Tk及随包依赖许可；架构和系统支持按实测及依赖约束标注，不声称未验证的通用架构／跨机器通过。不申请付费签名或公证、不绕过系统安全设置。
- 不访问真实Downloads／用户状态／备份或凭证，不替换已安装App。默认后台测试；仅新候选产物及新人工材料允许任务所必需的启动／GUI核对，用户窗口不动。原始证据本地保存，构建产物不入Git。
- 候选实现：PyInstaller6.22.3 onedir/windowed冻结，固定PBS20261013／CPython3.12.15／Tcl与Tk9.0.4，arm64；运行时资产、许可资产及构建wheel均有SHA256约束。新增可重复准备、冻结和只读审查入口，保留本机依赖构建模式及其全部原测试。只新增App启动诊断元数据和冻结失败中文说明；分类／扫描／身份／哈希／执行／日志／撤销实现不改。接手发布基线中的旧测试和37份兼容源码夹具字节保持，原625完整ID保留，无删用例、降低断言或新增skip。
- 本轮实际后台验证：447项，failure/error/skip=0；新增15项打包／隔离／依赖／链接／失败及防覆盖测试，总640 ID，193 GUI项单列未运行。原625测试无契约适配或字节改动。本轮结果来自新人工沙盒及固定新Python，不借用历史432通过。
- 运行独立性：未插桩候选的真实冻结入口，在干净环境、最小PATH、不同cwd、仓库外中文／空格／特殊路径及无效PYTHONHOME／PYTHONPATH／TCL_LIBRARY／TK_LIBRARY下隐藏到达mainloop。sys.executable／sys.path、当前模块、Tk脚本／扩展及实际非系统动态库均来自App或系统，未使用个人Python、venv或repo。未选来源、无计划、自动检查关闭，人工文件与状态未操作；重复启动拒绝第二窗口，关闭后可重开；损坏副本内置Tk数据的诊断通过。
- GUI证据层次：三文件预览／整理取消／明确确认移动／撤销取消／还原通过，五身份、字节、原目录身份、目标不存在、两日志healthy、计划及确认字节不变。该往返使用仅本地的测试钩子冻结副本，源码hash／运行时pin与候选相同；正式候选不含钩子／测试／夹具。程序化弹窗回答非原生人工点击。另一隐藏冻结副本注入1.5秒准备I/O，关闭回调约201ms、返回约212ms，后台自然结束，不join或强杀。
- 分发审查：候选只包含当前22模块的冻结代码、148个分析后的运行模块、标准运行数据、ICNS及许可证；全部5个真实Mach-O为arm64，12处链接均在包内，加载依赖只指向包或系统。最低系统声明11.0、实测27.0（26A428）；不能声称旧系统或跨机通过。两个出现的/Users/Barney字符串来自CPython ntpath人工文档示例，不是个人路径或凭证；代码对象中无当前开发者／构建沙盒路径。源头元数据额外的zlib-ng许可引用按同commit构建源码核对，macOS Tcl使用SDK zlib，实际许可文本保留，不虚构该组件。
- 产物：忽略目录build/release.noindex/candidate-0.1.0-final中生成App、可挂载DMG、SHA256SUMS、逐文件清单和拟Release说明；版本均0.1.0，依据接手时无tag／Release。DMG挂载／只读内容hash／Applications入口／复制到人工路径后的冻结启动／校验和／卸载通过，不在镜像写状态、不安装。独立新venv重复构建成功，同源及同运行时pin；三个归档／签名文件字节不同，未宣称确定性构建。
- 失败尝试及限制：首次人工根的Downloads／downloads在大小写不敏感文件系统冲突，保留现场后另建新根；两处猜测的官方资料路径404，改用固定源commit树和构建脚本；严格审查曾把LC_ID_DYLIB当成加载依赖，改为明确区分后真实加载命令通过，错误记录保留。全部原始日志／清单／人工数据／原生诊断／许可来源证据仅留本地，绝对路径见执行交付，不进入公开仓库。
- 主控独立复验（2026-10-15）：已只读核对主控controller-summary，结论“程序化独立复验通过；待发布文案收尾与最终产物复核”。独立447项failure/error/skip=0，原625ID与旧源码／测试／37份夹具保留；22当前模块、两启动入口及148模块字节码比对通过，5 Mach-O arm64、12内部链接、许可／签名／清单／hash和未插桩启动／搬迁／LaunchServices／DMG复制启动通过。本地钩子副本三文件双取消及还原、身份／字节／日志／不可变证据通过，1.5秒I/O关闭约208.6ms、心跳21.1ms。此为主控独立证据，区别于上列执行侧测试，不扩大到跨机、旧系统、互联网Gatekeeper或用户原生操作。
- 发布说明收尾（执行侧，2026-10-15）：仅scripts/build_distributable.py的Release说明及DMG说明改成长期有效的“0.1.0公开预览版”，保留arm64、最低声明11.0／仅实测27.0、无Developer ID／公证、跨机／Gatekeeper／原生未验证及核对官方Release与校验和说明。README未改，正式Release出现前仍不提供虚构下载链接。新增2项文案回归，17项针对性测试failure/error/skip=0；原640 ID（含最初625）及原断言保留，总642；本轮未重跑完整后台或193 GUI项，不借主控447结果冒充本轮新测。
- 最新待发布材料：独占新目录build/release.noindex/preview-0.1.0-release-text-144f/，含dist/文件整理助手.app、doc-selecter-0.1.0-macos-arm64.dmg、SHA256SUMS、build-manifest.json和release-notes.md，未覆盖旧候选。22源码、两启动入口、许可证、固定依赖和图标不变；148冻结模块和两入口字节码与已验候选一致。重建App仅FileOrganizer可执行、base_library.zip和CodeResources三个归档／签名文件字节变化，属于已知非确定性重建；没有新增App业务内容。签名深度严格校验、包内依赖审查、DMG只读挂载清单／App逐文件hash／说明文案／校验和／卸载通过，额外仅一次隐藏诊断启动，无可见窗口或文件操作。执行侧新证据仅本地保留，绝对路径见交付，不写公开原始日志。
- 停点：发布说明收尾完成，待主控最终产物核对后发布；已验证、尚未提交。main／c92c0fde983d7849820c28ce669b47a5e4f23bc8，主控既有交接节已保留／原位更新，未commit/push、未创建正式tag或Release、未替换／操作已安装App或旧私有项目。候选有本地ad-hoc签名及资源封印，无Developer ID／公证；另一台干净Mac、其他系统、网络隔离／Gatekeeper、用户原生点击仍未验证。主控独立通过后才正式发布与用户体验，不自动推进。


## 开源快照基线（2026-10-15，新增任务实施前）

- 公开源码交付：从已收口的私有版本提取干净源码快照，不带原仓库 Git 历史、本机配置、运行状态或过程记录。原私有开发仓库继续保留。
- 功能保持原版本；构建脚本默认 Python 从固定个人路径改为当前解释器，也可用 `--python` 指定。新增可复用的后台验证入口。
- 原本机 App 的日常体验获用户认可；该反馈不代表其他机器适配或所有原生场景通过。
- 公开快照后台回归 432 项通过，failure/error/skip=0；193 项 GUI 未运行，总 625 个用例 ID 全部保留。剩余项归档的专项原生人工验收仍未完成。
- App 依赖本机 Python / Tk，没有自包含运行时、Developer ID 或公证；未发布二进制安装包。

## 本次开源核对

- 当前 22 个核心模块与已收口私有版本逐字一致，测试断言及用例 ID 保留。
- 兼容性测试所需的两个旧版源码作为测试夹具收录，37 个文件逐字来自原固定提交，读取时校验 SHA256；不携带原 Git 历史或开发记录。
- 首次后台验证因测试对旧 Git 历史的依赖及临时路径别名失败；修正测试材料入口和沙盒规范路径后，432 项全部通过。未改变核心实现或放宽断言。
- 公开材料不含个人本机路径、配置、运行记录、日志、截图、构建产物或真实凭证；保留测试中明确人工构造的隐私名称和密钥头字符串，以验证保护规则。
- 正式图标不含文本或 EXIF 元数据；仅公开源码与 MIT 许可证，不发布本机 App 二进制。
- 远端发布状态以 GitHub 实际可见性和提交核对为准；功能阶段沿用既有验收边界。

## 恢复入口

`AGENTS.md` → 本文件 → `README.md`。后续按用户新需求恢复，不自动追加优化任务。
