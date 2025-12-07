# 项目运行指南

## 编译完成后的运行步骤

### 1. 找到编译好的可执行文件

编译完成后，可执行文件通常位于：

```
D:\lab_files\CS120\project3-main\build\Release\
├── Node1.exe
├── Node2.exe
└── Node3.exe
```

或者（如果在Debug模式下编译）：

```
D:\lab_files\CS120\project3-main\build\Debug\
├── Node1.exe
├── Node2.exe
└── Node3.exe
```

**提示**：您可以在Visual Studio的"输出"窗口中查看可执行文件的完整路径。

### 2. 准备配置文件

确保以下配置文件存在于**项目根目录**（`D:\lab_files\CS120\project3-main\`）：

- `config.txt` - 网络配置（IP地址和端口）
- `configPING.txt` - Ping测试配置
- `INPUT.txt` - 测试数据（如果需要）

**重要**：可执行文件运行时会在**当前工作目录**查找这些配置文件。建议：
- 将配置文件复制到可执行文件所在目录，或者
- 在可执行文件所在目录运行程序

### 3. 运行各个节点

#### 运行Node1（终端节点）

1. **打开命令提示符或PowerShell**
2. **导航到可执行文件目录**：
   ```cmd
   cd D:\lab_files\CS120\project3-main\build\Release
   ```
   或（如果是Debug模式）
   ```cmd
   cd D:\lab_files\CS120\project3-main\build\Debug
   ```

3. **运行Node1**：
   ```cmd
   Node1.exe
   ```

4. **功能**：
   - 点击"Part3 Ping 1->3"按钮可以ping其他节点
   - 确保音频设备已连接（用于Aethernet通信）

#### 运行Node2（路由器节点）⚠️ 需要管理员权限

Node2需要运行两个Python脚本来处理ICMP数据包：

1. **以管理员身份打开命令提示符**
   - 右键点击"命令提示符" → "以管理员身份运行"

2. **导航到项目根目录**：
   ```cmd
   cd D:\lab_files\CS120\project3-main
   ```

3. **启动sniffICMP.py**（捕获ICMP数据包）：
   ```cmd
   python sniffICMP.py
   ```
   - 这个脚本会持续运行，保持窗口打开
   - 或者使用 `start` 命令在后台运行：
     ```cmd
     start "sniffICMP" python sniffICMP.py
     ```

4. **打开另一个管理员命令提示符窗口**，运行sendICMP.py：
   ```cmd
   cd D:\lab_files\CS120\project3-main
   python sendICMP.py
   ```
   - 或者使用 `start` 命令：
     ```cmd
     start "sendICMP" python sendICMP.py
     ```

5. **在普通命令提示符中运行Node2.exe**：
   ```cmd
   cd D:\lab_files\CS120\project3-main\build\Release
   Node2.exe
   ```

**注意**：
- Python脚本需要管理员权限（因为需要raw socket和网络数据包捕获）
- 确保已安装scapy：`pip install scapy`
- 确保已安装Npcap（不是WinPcap）：https://nmap.org/npcap/

#### 运行Node3（客户端节点）

1. **打开命令提示符**
2. **导航到可执行文件目录**：
   ```cmd
   cd D:\lab_files\CS120\project3-main\build\Release
   ```

3. **运行Node3**：
   ```cmd
   Node3.exe
   ```

### 4. 使用辅助脚本（可选）

您可以使用之前创建的 `run_node2.bat` 脚本来简化Node2的启动：

1. **以管理员身份运行**：
   ```cmd
   # 右键点击 run_node2.bat → "以管理员身份运行"
   ```

2. 脚本会自动启动两个Python脚本，然后您可以运行Node2.exe

### 5. 测试流程

#### 测试1：ICMP Echo（Task 1）

1. 启动Node1和Node2
2. 在Node1的GUI中点击"Part3 Ping 1->3"按钮
3. 应该能看到ping响应和RTT时间

#### 测试2：通过路由器通信（Task 2）

1. 启动Node1、Node2和Node3
2. 确保Node2的Wi-Fi热点已开启，Node3已连接
3. 在Node3中使用系统ping命令：
   ```cmd
   ping [NODE1的IP地址] -n 10
   ```

#### 测试3：NAT功能（Task 3）

1. 确保Node2连接到校园网
2. 在Node3中ping外部服务器：
   ```cmd
   ping 1.1.1.1 -n 1000
   ```
3. 在Node1中ping外部服务器：
   ```cmd
   # 在Node1的GUI中点击ping按钮，目标设置为1.1.1.1
   ```

### 6. 常见问题

#### 问题1：找不到配置文件

**解决方案**：
- 将配置文件复制到可执行文件所在目录
- 或者在项目根目录运行可执行文件

#### 问题2：Python脚本权限错误

**解决方案**：
- 确保以管理员身份运行Python脚本
- 检查Windows防火墙设置

#### 问题3：找不到音频设备

**解决方案**：
- 确保音频设备已连接
- 检查Windows音频设置
- 在Node1/Node2中可能需要选择正确的音频设备

#### 问题4：ICMP数据包无法发送/接收

**解决方案**：
- 确保Python脚本正在运行（Node2需要）
- 检查网络配置（config.txt中的IP地址）
- 确保防火墙允许ICMP流量

### 7. 在Visual Studio中直接运行

您也可以在Visual Studio中直接运行：

1. **设置启动项目**：
   - 在解决方案资源管理器中，右键点击 `Node1`、`Node2` 或 `Node3`
   - 选择"设为启动项目"

2. **设置工作目录**：
   - 右键点击项目 → "属性" → "调试"
   - 设置"工作目录"为项目根目录：`$(ProjectDir)..\..\..\`
   - 或者设置为：`D:\lab_files\CS120\project3-main`

3. **按F5运行**或点击"本地Windows调试器"

**注意**：如果要在Visual Studio中运行Node2，需要先手动启动Python脚本。

### 8. 快速启动检查清单

- [ ] 编译完成（在Visual Studio中Build成功）
- [ ] 配置文件已准备（config.txt, configPING.txt等）
- [ ] Node2的Python脚本已安装（scapy, Npcap）
- [ ] 音频设备已连接（Node1和Node2需要）
- [ ] 网络配置正确（IP地址匹配）
- [ ] 防火墙允许ICMP流量
- [ ] Node2的Python脚本以管理员身份运行

### 9. 推荐的运行顺序

1. **首先启动Node2的Python脚本**（需要管理员权限）
   ```cmd
   # 管理员命令提示符
   cd D:\lab_files\CS120\project3-main
   start "sniffICMP" python sniffICMP.py
   start "sendICMP" python sendICMP.py
   ```

2. **然后启动Node2.exe**
   ```cmd
   cd D:\lab_files\CS120\project3-main\build\Release
   Node2.exe
   ```

3. **启动Node1.exe**
   ```cmd
   cd D:\lab_files\CS120\project3-main\build\Release
   Node1.exe
   ```

4. **启动Node3.exe**（如果需要）
   ```cmd
   cd D:\lab_files\CS120\project3-main\build\Release
   Node3.exe
   ```

现在您可以开始测试项目了！

