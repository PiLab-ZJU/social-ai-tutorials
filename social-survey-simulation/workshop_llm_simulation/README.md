# 模拟社会调查回答

本次工作坊使用 CSS2021 的 500 条训练记录和 120 条测试记录，比较直接提问、改变提示方式和 LoRA 微调后，模型回答与受访者真实回答的一致程度。

从[第 01 课《数据处理》](20261128workshop/CSS2021公平感课堂/500训练_120测试/课堂实验_分课版/01_数据处理.ipynb)开始。9 份 notebook 均保留了运行输出，可以直接阅读。动手实验时，用 Jupyter 按课号运行。第 05B 课检验打乱选项后模型表现如何变化，第 06 课按三类测试情形比较结果。第 07、08 课为选做。

## 下载课堂模型

阅读已运行的 notebook 可以直接从第 01 课开始。首次在本地运行 Qwen 推理或 LoRA 训练前，请下载 [Qwen2.5-0.5B-Instruct 权重（988 MB）](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/resolve/main/model.safetensors?download=true)。

将下载的 `model.safetensors` 放进 `20261128workshop/CSS2021公平感课堂/500训练_120测试/model/`，与已有的 `config.json` 和 `tokenizer.json` 放在一起。各课 notebook 会从这个目录加载模型。

## 工具与论文

- **AlignSurvey 工具包**支持问卷回答模拟与评分，课堂随附 `0.3.0a5` 安装包。[PyPI 项目主页](https://pypi.org/project/alignsurvey/)
- **AlignSurvey · AAAI 2026** 提出覆盖社会调查流程的基准，用于评估模型在个体和群体层面与受访者的一致程度。[AlignSurvey: A Comprehensive Benchmark for Human Preferences Alignment in Social Surveys](https://ojs.aaai.org/index.php/AAAI/article/download/41236/45197)
- **SAFO · ACL 2026** 研究如何在模型训练中改善弱势子群体的预测表现，同时兼顾总体准确率和训练稳定性。[SAFO: Stable Adaptive Fairness Optimization for LLM-Based Social Survey Simulation](https://aclanthology.org/2026.acl-long.1458/)
