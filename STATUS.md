# L4D2 Native Port — 状态记录（外部记忆）

## 仓库用途
- 公开仓库 `a3080499571-cell/l4d2-port`：只放 CI workflow、补丁、状态记录、公开产物（Releases）
- 源码不放进仓库，全部由 workflow 在云端从公开上游拉取

## 上游源码
- L4D2 开发树（2026-12 泄露）：https://github.com/3kh0/left-4-dead-2 （2.33GB 解压，depth1 约 513MB；cpp 5526 / h 5149 / vpc 213）
- Android Source 底座：nillerusr/source-engine（waf、Android/Arm/64bit/Touch 支持）
- 参考分支：PowerSiderS/csso-android（TF2 2018 源码，64bit）；L4D2 2009 树为 32 位时代代码

## 已完成（2026-12-20）
1. 探针 `probe-l4d2`（run 50553072579）成功：
   - clone 513MB；cpp 5526 / h 5149 / vpc 213
   - 源码自带 Linux 基础设施：`devtools/makefile_base_posix.mak`、`devtools/bin/vpc`（bash 包装）、`devtools/bin/vpc2linuxmake.pl`、`external/vpc` 源码
   - `clang++ -fsyntax-only tier1/pathmatch.cpp` 通过（无报错）
2. 公开仓库 `l4d2-port` 建立；workflow：`probe-l4d2.yml`、`build-l4d2-linux.yml`
3. `build-l4d2-linux`（run 50553485829）试跑：
   - vpc2linuxmake.pl 生成了一部分：filesystem_stdio、videocfg、soundemittersystem、materialsystem 的 .mak 和 lib/linux/system/valve_linux_libs.mak
   - 中途失败：`can't open include file ../../vpc_scripts/source_exe_con_win32_base.vpc`（缺失，忽略）；`no start block found, } found instead at devtools/bin/vpc2linuxmake.pl line 498` → 解析中断
   - tier0/tier1 没有生成 makefile，`make -C tier1 all` 报 No rule to make target 'all'

## 下一步
1. 修 `vpc2linuxmake.pl` 第 498 行附近解析（或改用 `external/vpc` 源码编译 `vpc_linux`）
2. 生成 tier0/tier1/engine 的 Linux mak → 试编，收集报错
3. 再评估接 Android（SDL2/EGL/GLES/OpenAL）与 L4D2 2009 代码 64 位移植
4. 大文件（APK/日志）走 GitHub Releases；文本记录持续更新本文件

## 关键事实备份
- 64 位：nillerusr source-engine README 声明 64bit 支持；32 位时代 L4D2 代码需改 64 位或并入新底座
- Outbreak（64 位 L4D2 Outbreak 模组）基于 Valve 授权的 CS:GO LTS → Strata 引擎；源码不开源
- Strata Source：引擎源码不可用，GitHub 仅有工具/UI
- FEX / Box64、Wine 容器方案（盖世/自研 l4d2-runtime）作为短期可玩路线
