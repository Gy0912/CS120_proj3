# Aethernet项目 - Windows移植版

本项目已从Linux环境移植到Windows环境。

## 主要修改

1. **ICMP.h**: 
   - 移除了未使用的头文件引用
   - 修改为使用文件而非Linux FIFO管道
   - 添加了跨平台支持

2. **sendICMP.py**:
   - 支持Windows文件I/O
   - 改进了错误处理
   - 添加了Windows raw socket权限检查

3. **sniffICMP.py**:
   - 支持Windows文件I/O
   - 使用环境变量配置目标IP
   - 改进了错误处理和超时机制

4. **CMakeLists.txt**:
   - 改进了Boost库的查找逻辑
   - 支持多种Boost安装方式（vcpkg、手动安装等）

## 快速开始

1. 按照 `WINDOWS_SETUP.md` 中的说明安装所有依赖

2. 编译项目：
   ```cmd
   mkdir build
   cd build
   cmake .. -DCMAKE_BUILD_TYPE=Release
   cmake --build . --config Release
   ```

3. 运行NODE2（需要管理员权限）：
   ```cmd
   # 以管理员身份运行
   run_node2.bat
   # 然后在另一个窗口运行
   Node2.exe
   ```

4. 运行NODE1和NODE3：
   ```cmd
   Node1.exe
   Node3.exe
   ```

## 重要提示

- **管理员权限**：运行NODE2的Python脚本需要管理员权限
- **防火墙**：确保Windows防火墙允许ICMP流量
- **Npcap**：必须安装Npcap（不是WinPcap）才能使用scapy捕获数据包
- **Boost库**：确保Boost库正确安装和配置

## 文件说明

- `WINDOWS_SETUP.md`: 详细的Windows设置指南
- `run_node2.bat`: 辅助脚本，用于启动NODE2的Python组件
- `cpp2py`: Python到C++的通信文件（自动创建）
- `py2cpp`: C++到Python的通信文件（自动创建）

## 故障排除

如果遇到问题，请参考 `WINDOWS_SETUP.md` 中的故障排除部分。

