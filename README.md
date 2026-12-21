<p align="center">
  <img src="./assets/wordmark.svg" width="650" alt="Social AI Tutorials · PiLab-ZJU">
</p>

<p align="center">面向社会科学研究者、教师和学生的 AI 实践教程</p>

<p align="center">
  <a href="https://github.com/PiLab-ZJU">PiLab-ZJU</a> ·
  <a href="./social-survey-simulation/">课程指南</a> ·
  <a href="./social-survey-simulation/slides/20261128社会模拟.pdf">讲座 PDF</a> ·
  <a href="./social-survey-simulation/workshop_llm_simulation/20261128workshop/">工作坊代码与数据</a> ·
  <a href="https://pypi.org/project/alignsurvey/">AlignSurvey on PyPI</a>
</p>

## 教程导览

| 模块 | 关注的问题 | 学习材料 |
| --- | --- | --- |
| **社会调查模拟**<br>Social Survey Simulation | 模型能否预测个人选择，重现群体差异？ | [课程指南](./social-survey-simulation/) · [讲座 PDF](./social-survey-simulation/slides/20261128社会模拟.pdf) |
| **AI 与社会科学**<br>AI for Social Science | 如何把数据采集、文本分析和社会模拟串成可复现的研究流程？ | [课程目录](./ai-for-social-science/)（整理中） |
| **未来教师**<br>Future Teacher | 教师如何借助 AI 设计课程、组织课堂活动、评价学习效果？ | [独立教程仓库](https://github.com/PiLab-ZJU/Future_Teacher) · [本地目录](./future-teacher/) |

## 从社会调查模拟开始

两位受访者对同一道题给出了不同答案。如果模型恰好把两人的选择对调，**群体比例完全正确，个人预测却全错了**。工作坊用 CSS2021 的 500 条训练记录和 120 条测试记录，带你分别检验这两个层面的表现。

- **先了解研究方法**　阅读[《大语言模型驱动的社会模拟》](./social-survey-simulation/slides/20261128社会模拟.pdf)，了解研究范式、技术演进与实验设计。
- **直接看实验结果**　打开[第 06 课 · 三组评分](./social-survey-simulation/workshop_llm_simulation/20261128workshop/CSS2021公平感课堂/500训练_120测试/课堂实验_分课版/06_三组评分.ipynb)，比较直接提问和 LoRA 微调在不同受访者、不同题目上的表现。无需安装环境。
- **动手复现**　按[课程指南](./social-survey-simulation/)配置环境，从[工作坊代码与数据](./social-survey-simulation/workshop_llm_simulation/20261128workshop/)开始，依次完成数据处理、提示对照、模型微调和评分。选做实验包括情境访谈和邻居互动。

## AlignSurvey 工具包

我们在 [PyPI 发布的 AlignSurvey](https://pypi.org/project/alignsurvey/) 支持生成或导入问卷回答、核对个人选择、比较群体分布，以及模拟多轮社会互动。使用 Python 3.9 或更高版本，即可安装课堂使用的预发布版并运行内置示例。

```bash
python -m pip install alignsurvey==0.3.0a5
python -m alignsurvey
```

示例使用 4 位虚构受访者，无需 API 密钥、GPU 或模型权重。[查看示例结果和指标解释](./social-survey-simulation/#用-alignsurvey-跑通第一个实验)
