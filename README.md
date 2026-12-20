# 舌诊图像智能分析

上传一张舌象照片，系统自动完成：**质量检测 → 颜色校正 → 舌体分割 → 舌色/苔色等多项特征识别**，并在网页上展示结果。

## 技术栈

- Python 3.10（Miniconda 环境 `tongue`）
- 图像处理：NumPy / OpenCV / Pillow
- 机器学习基线：scikit-learn（SVM）
- 深度学习：PyTorch + ResNet18（分类）、U-Net（分割）
- 后端：FastAPI + uvicorn；前端：单个 HTML 文件

## 目录结构

```text
tongue-diagnosis/            ← 项目根目录
├── README.md                ← 本文件（全程更新）
├── .gitignore               ← 忽略数据、模型、输出
├── requirements.txt         ← 依赖清单（阶段 2 起维护）
├── data/
│   ├── raw/                 ← 原始照片，按人分文件夹：raw/person_001/…
│   ├── processed/           ← 颜色校正后的图片
│   └── splits/              ← 训练/验证/测试划分清单（CSV）
├── src/
│   ├── preprocess/          ← 阶段 1：质量检测、颜色校正
│   ├── features/            ← 阶段 3：传统特征提取
│   ├── classify/            ← 阶段 3~4：分类
│   ├── segment/             ← 阶段 5：分割
│   └── explain/             ← 阶段 6：可解释性
├── app/                     ← 阶段 2 起：FastAPI 后端 + 网页
│   ├── main.py              ← 全部接口
│   ├── pipeline.py          ← 质量检测→校正→分割→分类的统一流程
│   └── static/
│       └── index.html       ← 网页前端
├── tests/                   ← 阶段 6 起：pytest 单元测试
├── models/                  ← 训练好的模型权重（不入 git）
├── outputs/                 ← 对比图、指标表、热力图、报告（不入 git）
├── scripts/                 ← 一次性实验脚本
└── docs/                    ← 执行计划、问题记录、技术报告
```

## 怎么跑

- 环境准备：`conda activate tongue`（安装步骤见 [docs/2026-12-05-详细执行计划.md](docs/2026-12-05-详细执行计划.md)）
- 网页系统（阶段 2 起）：`uvicorn app.main:app --reload`，浏览器打开 <http://127.0.0.1:8000/>
- 本段随项目进度持续补充。

## 进度

- [ ] 阶段 0：起步（环境、仓库、热身脚本）
- [ ] 阶段 1：图像预处理（质量检测、颜色校正）← 进行中
- [ ] 阶段 2：最小网页系统
- [ ] 阶段 3：数据与基线模型
- [ ] 阶段 4：深度学习分类
- [ ] 阶段 5：舌体分割
- [ ] 阶段 6：可解释性与完善
- [ ] 阶段 7：总结
