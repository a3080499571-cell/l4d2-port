# L4D2 Android 原生移植 · 源代码/移植总文档

> 公开仓库：`a3080499571-cell/l4d2-port`（CI、补丁、文档、产物）
> 目的：把 **nillerusr 开源 Android Source 底座** 与 **L4D2 2009–2012 游戏代码** 拼成可稳定运行的 ARM64 原生 L4D2，并开源。
> 规则：每轮云端编译/修改后更新本文件与 `STATUS.md`；关键决策记 `docs/DECISIONS.md`。

## 1. 路线与依据
- 旧路线（2009 泄露树直接编）：已放弃（缺 Linux 工程、缺库、32 位遗留多）。
- 现路线：**nillerusr/source-engine（Source 2013 / TF2 2018 泄露血缘，Android/ARM/64 位支持）** + **L4D2 游戏层**（来自 `3kh0/left-4-dead-2` 泄露树，约 2011–2012 世代：有 The Sacrifice/Cold Stream、无 The Last Stand）。
- 参照：手机里现成 APK（`com.valvesoftware.left4dead2`，35MB，46 个 arm64 so）是 Gregtard 私有分支 `l4d2_source_branch` + nillerusr 体系 + Epik 定制；**无源码**，只做二进制对照/oracle（strings、符号、行为），不作为源码依据。

## 2. 上游与版本
| 项 | 地址/版本 | 备注 |
|---|---|---|
| 引擎底座 | https://github.com/nillerusr/source-engine (master；README 称基于 TF2 2018 泄露，waf 构建) | 分支：android/misalign-fixes/64bits/ToGLES3 等 |
| L4D2 代码 | https://github.com/3kh0/left-4-dead-2 （2026-12 泄露，5526 cpp / 5149 h / 213 vpc） | 也有 `dreadcraftteam/left4dead2_src` |
| 工具链 | NDK r10e + clang 11.1.0（wiki 指定）；用 actions/cache 缓存 | wscript 只支持 `-4/--32bits`，**没有 --64bits**；aarch64 自动 64 位 |
| 锁定版本 | Protobuf 2.3、Squirrel 3.0.4、Speex、IVP 物理、引擎接口结构 | 不可乱升，协议/脚本/物理绑定 |
| 可升级最新 | SDL2 2.x、FFmpeg LTS、FreeType/HarfBuzz、libjpeg-turbo、libpng、zlib、OpenAL-soft、MojoShader、EasyTier、Crashpad | 见 docs/DECISIONS.md |

## 3. 云端构建（GitHub Actions，公开仓库）
- workflow：`.github/workflows/nillerusr-android.yml`
  - cache `/tmp/nsrc`（nillerusr 仓库）
  - 下载 NDK r10e + clang 11（runner 上，不占手机流量）
  - configure：`python3 ./waf configure -T release --togles --android=aarch64,host,21 --disable-warns`
  - build：`python3 ./waf build -j4`（最长 1 小时）
  - 日志：`/tmp/configure.log`、`/tmp/build.log` 作为 artifact `nillerusr-android-logs`
- 2026-12-20 运行记录：50585036494 失败于 `waf: error: no such option: --64bits` → 已修正并触发 50586773494。
- 旧 2009 路线 workflow（probe-l4d2.yml、build-l4d2-linux.yml、autofix-l4d2.yml）已过时，待清。

## 4. 代码结构（底座）
- `engine/`：引擎核心；`tier0/1/2/3`、`vstdlib`、`mathlib`
- `materialsystem/`：渲染（`--togles` → ToGL 全局 GLES3 后端，`togl/` 目录）
- `game/`：`client/`、`server/`、`shared/`（当前 hl2/episodic/tf/cstrike/dod 等模块）
- `launcher/`：Android 启动器与 JNI；`scripts/`：waf 构建脚本与 `waifulib/xcompile.py`；`wscript`：选项（`--build-games`、`--togles`、`--android=`）
- 游戏模块选择：`--build-games=...`

## 5. 需要接的 L4D2 游戏层（任务清单）
1. 从泄露树搬 `game/client/terror`（约 174 文件）、`game/server/terror`（约 536 文件）、`game/shared`（对应）、资源脚本（`scripts/vscripts`、`scripts/population` 等）
2. wscript 增加 l4d2/terror 游戏模块（参考现有 tf/hl2 定义），生成 `client.so`/`server.so` 构建目标
3. 接口对齐（本任务最大头）：`public/` 下引擎接口头（IVEngineClient、IVModelInfo、IEngineSound、IGameEventManager2、IServerGameDLL、IServerGameClients、ILuaInterface/VScript 等）版本/虚函数/结构体差异，逐项修
4. 网络/协议：Protobuf 2.3 保持；net messages / user messages 版本对齐
5. Steam 相关：nillerusr 底座无 Steam 服务器浏览器/成就；L4D2 代码里 SteamAPI/steam_api 调用需 stub 或接 Goldberg SteamEmu（开源）
6. 渲染：先 ToGLES3（--togles）；Vulkan（shaderapivk）后续再考虑
7. 资源：使用 `/sdcard/L4D2Library/steamapps/common/Left 4 Dead 2`（16GB PC 游戏包），VPK 挂载/游戏目录定位、`gameinfo.txt`、cfg 适配
8. 启动器/触控/Mod：我们现有 Compose 启动器思路可复用；Mod 直接放 `left4dead2/addons`（共享存储）

## 6. 已知坑
- `waf configure` **没有 `--64bits`**；aarch64 自动 64 位；只有 `-4/--32bits`
- clone 必须 `--recursive --depth 1`（子模块：waf、thirdparty 等）
- clang 11 来自 llvm 11.1.0 预编译包；NDK r10e 从 dl.google.com 下载
- 2009 泄露树：459 个 `.lib` 是 Git LFS 指针；缺 `ceglib.lib`、缺 `source_dll_win32_base.vpc` 等（与现路线无关，记录备查）
- 泄露树时代判断：有 c13m1/Cold Stream，无 c14m1/The Last Stand
- 参照 APK 是 2026-12-12 的 nillerusr 内核 + Gregtard Vulkan 分支 + Epik 补丁；不需要追它

## 7. 验证标准（里程碑）
- [ ] M1：nillerusr-android workflow 绿（arm64 底座编过）
- [ ] M2：加入 L4D2 模块，`libclient.so/libserver.so` 编过
- [ ] M3：能启动进主菜单 / 进一张地图（单机）
- [ ] M4：触控/音频/存档/Mod 可用；局域网
- [ ] M5：开源仓库发布 APK + 文档

## 8. 通信/日志规则
- 每轮：更新 `STATUS.md`（本轮结果/报错/下一步）
- 关键决策：写 `docs/DECISIONS.md`
- 大文件（APK/日志 zip）走 Releases 或 Actions artifact（短期）；小文本进仓库
- 不引用旧 Epik 项目文档当依据；二进制/日志/源码才作证据
