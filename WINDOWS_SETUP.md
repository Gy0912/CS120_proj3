# Windows 设置指南

本指南将帮助您在Windows上设置和运行Aethernet项目。

## 前置要求

### ⚠️ 重要提示：JUCE不支持MinGW编译器

**JUCE框架在Windows上只支持MSVC（Visual Studio）或Clang编译器，不支持MinGW。**  
如果您看到 `"MinGW is not supported"` 错误，请使用Visual Studio而不是MinGW。

### 1. 安装必要的软件

1. **Visual Studio 2019或更高版本**（包含C++开发工具）**（必需）**
   - 下载地址：https://visualstudio.microsoft.com/
   - **必须安装**：选择"使用C++的桌面开发"工作负载
   - 确保包含MSVC编译器和Windows SDK
   - **不能使用MinGW**：JUCE不支持MinGW编译器

2. **CMake** (3.23或更高版本)
   - 下载地址：https://cmake.org/download/
   - 安装时选择"Add CMake to system PATH"

3. **Boost库**
   - 选项A：使用vcpkg（推荐）
     ```cmd
     git clone https://github.com/Microsoft/vcpkg.git
     cd vcpkg
     .\bootstrap-vcpkg.bat
     .\vcpkg install boost:x64-windows
     ```
   - 选项B：手动安装
     - 下载Boost：https://www.boost.org/users/download/
     - 解压到 `C:\boost` 或 `C:\local\boost`
     - 设置环境变量 `BOOST_ROOT` 指向Boost根目录
     - **详细说明**：请参考 `BOOST_SETUP_GUIDE.md` 了解如何设置环境变量

4. **Python 3.x**
   - 下载地址：https://www.python.org/downloads/
   - 安装时选择"Add Python to PATH"

5. **Python依赖包**
   ```cmd
   pip install scapy
   ```

6. **Npcap**（用于Windows上的数据包捕获）
   - 下载地址：https://nmap.org/npcap/
   - 安装时选择"WinPcap Compatible Mode"

## 编译项目

1. 打开命令提示符（CMD）或PowerShell

2. 进入项目目录：
   ```cmd
   cd D:\lab_files\CS120\project3-main
   ```

3. 创建构建目录：
   ```cmd
   mkdir build
   cd build
   ```

4. 配置CMake：
   ```cmd
   cmake .. -DCMAKE_BUILD_TYPE=Release
   ```
   
   如果使用vcpkg安装的Boost，需要指定工具链：
   ```cmd
   cmake .. -DCMAKE_TOOLCHAIN_FILE=[vcpkg根目录]/scripts/buildsystems/vcpkg.cmake -DCMAKE_BUILD_TYPE=Release
   ```

5. 编译项目：
   ```cmd
   cmake --build . --config Release
   ```

   或者使用Visual Studio打开生成的.sln文件进行编译。

## 运行项目

### 重要提示

1. **管理员权限**：运行ICMP相关的Python脚本需要管理员权限，因为Windows上的raw socket需要管理员权限。

2. **防火墙设置**：确保Windows防火墙允许ICMP流量。

### 运行步骤

1. **对于NODE2**（路由器节点）：
   - 以管理员身份运行命令提示符
   - 启动sniffICMP.py：
     ```cmd
     python sniffICMP.py
     ```
   - 启动sendICMP.py：
     ```cmd
     python sendICMP.py
     ```
   - 运行编译好的Node2.exe

2. **对于NODE1和NODE3**：
   - 运行编译好的Node1.exe或Node3.exe

### 配置文件

确保以下配置文件存在并正确配置：

- `config.txt`：包含节点IP和端口配置
- `configPING.txt`：包含ping测试配置
- `INPUT.txt`：包含测试数据（如果需要）

## 故障排除

### Boost库未找到

如果CMake找不到Boost库，可以：
1. 设置环境变量 `BOOST_ROOT` 指向Boost安装目录
2. 或者在CMake配置时指定：`cmake .. -DBoost_INCLUDE_DIR=C:/boost`

### Python脚本权限错误

确保以管理员身份运行包含raw socket的Python脚本。

### Scapy在Windows上无法工作

1. 确保已安装Npcap（不是WinPcap）
2. 安装时选择"WinPcap Compatible Mode"
3. 重启计算机（如果需要）

### 文件管道问题

如果遇到文件读取/写入问题：
- 确保Python脚本和C++程序在同一个目录运行
- 检查文件权限
- 确保文件 `cpp2py` 和 `py2cpp` 可以正常创建和访问

## 项目结构说明

- `include/`：C++头文件和源文件
- `Node1/`, `Node2/`, `Node3/`：各节点的特定实现
- `sendICMP.py`：发送ICMP数据包的Python脚本（NODE2使用）
- `sniffICMP.py`：捕获ICMP数据包的Python脚本（NODE2使用）
- `config.txt`：网络配置
- `configPING.txt`：Ping测试配置

## 注意事项

1. Windows上的raw socket有严格限制，只能发送ICMP数据包，不能接收
2. 接收ICMP数据包需要使用Npcap/scapy
3. 文件管道（cpp2py, py2cpp）在Windows上使用普通文件，而不是FIFO
4. 确保所有节点在同一网络或正确配置路由

