# GO2 真机连接操作手册（新电脑版）

**适用**：Windows 11 + 宇树 GO2（EDU）+ 网线直连
**目标**：在一台全新的电脑上，从零装好环境，用 Python SDK 发指令让狗站起/趴下
**路线**：WSL2 Ubuntu 22.04 + 官方 Python SDK `unitree_sdk2_python`（不需要 ROS2，不需要编译 C++）
**首次耗时**：约 30–45 分钟（取决于下载速度）

> 本手册只保留一次成功的干净流程，不含失败尝试。
> 全程两种终端别混：**PowerShell** 敲 `wsl` / 防火墙 / `ping`；**Ubuntu 终端**敲 Linux / Python 命令。

---

## 0. 准备清单

- Windows 11 电脑（要有管理员权限）
- 一根网线
- 宇树 GO2 机器狗 + 遥控器
- 电脑能连 WiFi 上网（下载用；以太网口留给狗）
- 记住自己设的 Ubuntu 用户名和密码

---

## 1. 安装 WSL2 + Ubuntu 22.04

以**管理员身份**打开 Windows PowerShell，执行：

```powershell
wsl --install -d Ubuntu-22.04
```

- 如果提示需要重启：重启电脑。
- 重启后会自动弹出 Ubuntu 窗口：设置用户名（如 `autumn`）和密码（输入时不显示字符，正常）。**记住密码**。

验证：

```powershell
wsl -l -v
```

应看到 `Ubuntu-22.04`，`STATE = Running`，`VERSION = 2`。

打开 Ubuntu 终端的方式：开始菜单搜 **Ubuntu**，或在 Windows Terminal 的标签下拉里选 Ubuntu-22.04。

---

## 2. 安装 Ubuntu 基础工具

在 **Ubuntu 终端**执行：

```bash
sudo apt update
sudo apt install -y git python3-pip
```

- 输入密码时屏幕不显示字符，输完回车即可。

---

## 3. 安装官方 Python SDK

在 **Ubuntu 终端**执行：

```bash
cd ~
git clone https://github.com/unitreerobotics/unitree_sdk2_python.git
cd ~/unitree_sdk2_python
pip3 install --user . -i https://pypi.tuna.tsinghua.edu.cn/simple
```

- 成功标志：最后出现 `Successfully installed unitree-sdk2py-...`
- 验证：

```bash
python3 -c "import unitree_sdk2py; print('SDK OK')"
```

输出 `SDK OK` 即成功。

> 若电脑之前装过 ROS2、pip 提示 `setuptools` 冲突：先执行 `pip3 install --user "setuptools<80"`，再重跑上面的安装命令。

---

## 4. 配置 WSL 镜像网络（让 Ubuntu 借用 Windows 网卡）

在 **PowerShell** 执行：

```powershell
notepad $env:USERPROFILE\.wslconfig
```

首次会提示文件不存在 → 点“是”新建 → 写入并保存：

```ini
[wsl2]
networkingMode=mirrored
dnsTunneling=true
firewall=false
autoProxy=true
```

然后执行：

```powershell
wsl --shutdown
```

重新打开 Ubuntu 终端即可生效。

- `networkingMode=mirrored`：WSL 的 eth0 直接映射 Windows 以太网，能和狗（192.168.123.x）通信；默认 NAT 模式下 WSL 是 172.x 网段，连不到狗。
- `firewall=false`：关的是 Hyper-V 防火墙，**不是** Windows Defender 防火墙（Windows 防火墙在第 6 步单独放行）。

---

## 5. 给 Windows 以太网设静态 IP（连狗专用）

1. 打开：控制面板 → 网络和 Internet → 网络连接
2. 找到有线网卡（名字叫“以太网”，可能是 Intel/Realtek 网卡）→ 右键 → 属性
3. 双击 **Internet 协议版本 4 (TCP/IPv4)** → 选“使用下面的 IP 地址”
4. 填写：

| 项目 | 值 |
|---|---|
| IP 地址 | `192.168.123.100` |
| 子网掩码 | `255.255.255.0` |
| 默认网关 | 留空 |
| DNS 服务器 | 留空 |

5. 一路点确定。

- 为什么要设：狗固定 IP 是 `192.168.123.161`，网线直连没有 DHCP，必须手动同网段。
- WiFi 不用动，电脑照常上网。

---

## 6. 放行 Windows 防火墙的 DDS 端口

先查以太网网卡名（**管理员 PowerShell**）：

```powershell
Get-NetConnectionProfile | Select-Object Name,InterfaceAlias,NetworkCategory
```

确认名字（一般是“以太网”；如果显示“以太网 2”之类，就换成那个名字），然后执行：

```powershell
Set-NetConnectionProfile -InterfaceAlias "以太网" -NetworkCategory Private
New-NetFirewallRule -DisplayName "Unitree GO2 DDS" -Direction Inbound -Protocol UDP -LocalPort 7400-7500 -Action Allow -Profile Any -RemoteAddress LocalSubnet
```

- 第一行：把以太网从“公用”改为“专用”，避免被防火墙当公网拦截。
- 第二行：放行入站 UDP 7400-7500（DDS 通信端口）。
- 成功标志：输出 `PrimaryStatus : OK`。
- **这一步不能省**：省了会出现“能 ping 通，但发指令报 `send request error`”。

---

## 7. 开机 + 接线

1. 把狗**趴平**放在硬平坦地面上，周围 2 米清空；遥控器放手边。
2. 开机：**短按一次电源键，再长按 2 秒** → 等头部指示灯**绿色常亮**，机身与地面平行，即开机成功。
3. 网线：一头插电脑以太网口，一头插狗机身网口，插到底、留余量别绷紧。
4. 电脑连 WiFi 上网，以太网专用于连狗。

> 安全：狗未站起前保持趴姿；不要拖拽网线；不要用手拉狗的腿。

---

## 8. 验证并运行（Ubuntu 终端）

**① 看 Ubuntu 是否借到了 Windows 以太网的 IP：**

```bash
ip -br addr
```

找到带 `192.168.123.100/24` 的网卡名（通常是 `eth0`）。

**② 验证通信：**

```bash
ping -c 3 192.168.123.161
```

应看到 3 个包发出、3 个收到、0% 丢失。

**③ 运行控制示例：**

```bash
cd ~/unitree_sdk2_python
python3 ./example/go2/high_level/go2_sport_client.py eth0
```

- 如果第 ① 步查到的网卡名不是 `eth0`，把命令最后的 `eth0` 换成你的网卡名。
- 出现 `WARNING: Please ensure there are no obstacles around the robot...` 和 `Press Enter to continue...` 时，确认周围安全后按回车。
- 在 `Enter id or name:` 处按顺序输入：
  1. `stand_down` 回车 → 看到 `Test: stand_down, test_id: 2`（狗本来趴着，用于验证回包）
  2. `stand_up` 回车 → 狗站起
  3. `stand_down` 回车 → 狗趴下
  4. `Ctrl + C` 退出脚本
- 成功标准：**不出现 `send request error`，且狗有实际动作**。
- 只输入 `stand_up` / `stand_down`，不要输入翻转、跳跃等危险动作。

---

## 9. 以后每次连接（日常版，30 秒）

环境已装好，不需要重做第 1–6 步：

1. 狗趴平开机（短按一次 + 长按 2 秒，绿灯常亮）→ 插网线
2. Ubuntu 终端：
```bash
cd ~/unitree_sdk2_python
python3 ./example/go2/high_level/go2_sport_client.py eth0
```
3. 回车 → `stand_down` → `stand_up` → `stand_down` → `Ctrl+C`

熟练后可跳过 `ip -br addr`、`ping`、`import` 这些检查；报错时再回来按层排查。

---

## 10. 常见问题速查

| 现象 | 先查什么 |
|---|---|
| ping 不通 | Windows 以太网 IPv4 是不是 `192.168.123.100`；网线是否插对网口；狗是否开机（绿灯常亮）；Ubuntu `ip -br addr` 里有没有 `192.168.123.100`（没有就重做第 4 步 `wsl --shutdown` 后重开 Ubuntu） |
| ping 通但 `send request error` | 第 6 步防火墙规则有没有建成功、以太网是不是“专用”；命令最后参数是不是带 `192.168.123.100` 的网卡名；狗是否在阻尼模式（用遥控器调整或重启狗） |
| `python3` 找不到命令 | 你可能在 PowerShell 里敲了 Linux 命令——换回 Ubuntu 终端 |
| `import unitree_sdk2py` 失败 | 回第 3 步重跑 `pip3 install --user .`；确认在 Ubuntu 里、用的是同一个用户 |
| 狗没反应 | 先输入 `stand_down` 再 `stand_up`；确认狗趴平、电量足够；确认周围 2 米清空 |

---

## 安全红线

- 操作时狗周围 2 米清空，地面平坦、不湿滑。
- 不拖拽网线；搬动或换位置用遥控器或关机后搬。
- 只使用 `stand_up` / `stand_down`，不要玩翻转、跳跃、握手等动作。
- 遥控器放手边，随时准备接管。

---

## 一句话流程

```
管理员PowerShell: wsl --install -d Ubuntu-22.04
  → Ubuntu: apt 装 git/pip → git clone SDK → pip3 install --user .
  → PowerShell: 写 .wslconfig → wsl --shutdown
  → Windows: 以太网静态IP 192.168.123.100 → 防火墙放行 UDP 7400-7500
  → 狗趴平开机 → 插网线
  → Ubuntu: ip -br addr → ping 狗IP → go2_sport_client.py eth0
  → stand_down / stand_up / stand_down → Ctrl+C
```
