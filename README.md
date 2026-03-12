# Tetris 小游戏（Python + pygame）

## 环境准备

本项目推荐使用 Python 3.10+。

在终端中进入项目目录：

```bash
cd "/Users/haomo/Desktop/cursor/game"
```

### 1. 安装 Xcode 命令行工具（如有弹窗）

刚才在自动创建虚拟环境时，系统提示需要安装开发者工具。请在本机手动执行一次：

```bash
xcode-select --install
```

根据系统弹出的对话框完成安装（仅需一次）。

### 2. 创建虚拟环境 venv

安装完命令行工具后，在终端中执行以下命令创建名为 `venv` 的虚拟环境：

```bash
cd "/Users/haomo/Desktop/cursor/game"
python3 -m venv venv
```

创建成功后，目录中会出现 `venv` 文件夹。

### 3. 激活虚拟环境并安装依赖

```bash
cd "/Users/haomo/Desktop/cursor/game"
source venv/bin/activate
pip install -r requirements.txt
```

## 运行游戏

在激活虚拟环境的情况下运行：
l
```bash
cd "/Users/haomo/Desktop/cursor/game"
source venv/bin/activate
python tetris.py
```

## 操作说明

- 左方向键：方块左移  
- 右方向键：方块右移  
- 下方向键：加速下落  
- 上方向键：旋转方块  

消除行会增加分数，顶部堆满后游戏结束。

