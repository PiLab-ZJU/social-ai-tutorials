# Social Survey Simulation

给模型一份受访者的个人背景，再问它“总的来说，我是一个幸福的人”，它会和本人选同一项吗？

这组实验用 CSS2021 的 500 条回答训练模型，另留 120 条回答做测试。你将比较直接提问、改变提示和 LoRA 微调的效果，并检查模型的选择是否受选项排列影响。这里的“命中”指模型与受访者选择一致，主观感受没有标准答案。

## 讲座课件

[在线阅读 PDF](./slides/20261128社会模拟.pdf)

《大语言模型驱动的社会模拟——研究范式、技术演进与实操演练》于 2026 年 11 月 28 日在香港科技大学（广州）讲授，共 81 页。学习第 05 课前，可以先读第 65 页，了解为什么用 LoRA 微调模型。

## 用 AlignSurvey 跑通第一个实验

[AlignSurvey](https://pypi.org/project/alignsurvey/) 是我们为社会调查模拟和社会互动实验开发的 Python 工具包。你可以用它调用模型，也可以导入已有回答，逐题核对模型与真人的选择，再比较各选项在群体中的占比。第 08 课还会用到多轮互动，观察模拟受访者听到邻居的消息后是否改变选择。

使用 Python 3.9 或更高版本，从 PyPI 安装与课堂一致的预发布版，运行内置示例。示例无需 API 密钥、模型权重或 GPU。

```bash
python -m pip install alignsurvey==0.3.0a5
python -m alignsurvey
```

示例中有 4 位虚构受访者。所有人都回答生活满意度问题，只有 3 位在职者需要回答工作满意度问题。运行后，先看两个指标。

| 指标 | 示例结果 | 含义 |
| --- | --- | --- |
| `valid_response_rate` | 6/7（85.7%） | 7 条应答记录中有 6 条能解析为有效选项 |
| `paired_agreement` | 5/6（83.3%） | 6 条有效回答中有 5 条与参考答案一致 |

再看工作满意度一题。3 位受访者分别选择了三个不同档位，模型的两条有效回答却都选了最高档。即使总体一致率较高，模型仍可能低估群体内部的差异。

如需离线安装，可从[课堂安装包目录](./workshop_llm_simulation/20261128workshop/alignsurvey/dist/)下载 wheel，在文件所在目录运行 `python -m pip install --no-index ./alignsurvey-0.3.0a5-py3-none-any.whl`。

## 从哪里开始

- **只读结果**可以先看[第 06 课的评分表](./workshop_llm_simulation/20261128workshop/CSS2021公平感课堂/500训练_120测试/课堂实验_分课版/06_三组评分.ipynb)，再做下方练习。9 份 notebook 均保留了运行输出，无需下载模型。
- **动手复现**请[下载完整教程](https://github.com/PiLab-ZJU/social-ai-tutorials/archive/refs/heads/main.zip)，解压后进入 `social-survey-simulation/workshop_llm_simulation/20261128workshop/CSS2021公平感课堂/500训练_120测试/`。用 Jupyter 打开 `课堂实验_分课版/` 中的[第 01 课](./workshop_llm_simulation/20261128workshop/CSS2021公平感课堂/500训练_120测试/课堂实验_分课版/01_数据处理.ipynb)，按下表顺序运行，保留各课生成的文件。

首次运行本地 Qwen 推理或 LoRA 训练前，下载 [Qwen2.5-0.5B-Instruct 权重（约 988 MB）](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/resolve/main/model.safetensors?download=true)，将 `model.safetensors` 放在上述目录的 `model/` 中，与 `config.json` 和 `tokenizer.json` 同级。

## 课程导航

| 课程 | 实验任务 |
| --- | --- |
| [01 数据处理](./workshop_llm_simulation/20261128workshop/CSS2021公平感课堂/500训练_120测试/课堂实验_分课版/01_数据处理.ipynb) | 把受访者背景和题目拼成提示，检查测试输入是否隐藏了真实回答。 |
| [02 直接调用模型](./workshop_llm_simulation/20261128workshop/CSS2021公平感课堂/500训练_120测试/课堂实验_分课版/02_直接调用模型.ipynb) | 让模型直接回答一道新题，保存本地模型的预测作为比较基准。 |
| [03 模型内部原理](./workshop_llm_simulation/20261128workshop/CSS2021公平感课堂/500训练_120测试/课堂实验_分课版/03_模型内部原理.ipynb) | 从分词到选项概率，追踪模型如何选出一个字母。 |
| [04 比较四种提示](./workshop_llm_simulation/20261128workshop/CSS2021公平感课堂/500训练_120测试/课堂实验_分课版/04_比较四种提示.ipynb) | 固定受访者、题目和模型，改变参考信息，比较回答。 |
| [05 LoRA 微调](./workshop_llm_simulation/20261128workshop/CSS2021公平感课堂/500训练_120测试/课堂实验_分课版/05_LoRA训练.ipynb) | 用 500 条训练记录微调模型，观察同一道留出题的选项概率如何变化。 |
| [05B 选项换序对照](./workshop_llm_simulation/20261128workshop/CSS2021公平感课堂/500训练_120测试/课堂实验_分课版/05B_LoRA选项换序对照.ipynb) | 分别打乱字母标签和答案内容，检查模型是否偏好某个字母或位置。 |
| [06 三组评分](./workshop_llm_simulation/20261128workshop/CSS2021公平感课堂/500训练_120测试/课堂实验_分课版/06_三组评分.ipynb) | 把字母还原成问卷编码，再按受访者和题目是否在训练中出现过分组评分。 |
| [07 情境访谈（选做）](./workshop_llm_simulation/20261128workshop/CSS2021公平感课堂/500训练_120测试/课堂实验_分课版/07_选做_从问卷到情境访谈.ipynb) | 在免费培训公告里增加招聘消息，追问模拟受访者为何改变或保留原判断。 |
| [08 社会网络交互（选做）](./workshop_llm_simulation/20261128workshop/CSS2021公平感课堂/500训练_120测试/课堂实验_分课版/08_选做_社会网络交互.ipynb) | 让邻居传递招聘消息，比较独自作答、听到普通回应和听到具体岗位消息时的选择。 |

复现第 06 课时，请在第 02 课使用本地模式，并完成第 05B 课。评分前要核对两次预测的受访者、题目和选项排列。换序后，同一个字母可能代表不同答案。

## 课堂练习：微调在哪一组帮助最大？

下表来自[第 06 课保存的运行结果](./workshop_llm_simulation/20261128workshop/CSS2021公平感课堂/500训练_120测试/课堂实验_分课版/06_三组评分.ipynb)。每组有 40 条回答。“新人”和“新题”分别指训练记录中未出现过的受访者和题目。

| 测试组 | 直接提问命中数 | 换序训练后 LoRA 命中数 |
| --- | ---: | ---: |
| 同一人 × 新题 | 11 | 13 |
| 新人 × 旧题 | 7 | 17 |
| 新人 × 新题 | 10 | 15 |

先算每组的命中率提高了多少个百分点。再想一想，“新人 × 新题”组中，直接提问有 2 条回答无法识别。用 40 和 38 作分母，分别回答了什么问题？

<details>
<summary>展开核对计算和解释</summary>

“新人 × 旧题”提升最大，从 17.5% 升到 42.5%，提高了 **25 个百分点**。另外两组中，“同一人 × 新题”提高了 5 个百分点，“新人 × 新题”提高了 12.5 个百分点。

在“新人 × 新题”组，10/40 = 25.0%，表示全部任务中有多少得到了一致回答。10/38 ≈ 26.3%，表示只看可识别回答时有多少与真人一致。比较两种方法完成整份问卷的表现时，保留全部记录可以把无法识别的回答也计入评估。

合并三组，直接提问命中 28/120（23.3%），LoRA 命中 45/120（37.5%）。这次实验中，微调后仍有 75 条回答未命中。仅凭这次结果，无法判断换一份问卷后是否仍有同样的提升。

</details>

[工作坊文件](./workshop_llm_simulation/) · [MIT 许可证](./workshop_llm_simulation/LICENSE) · [工作坊源仓库](https://github.com/cxlin123/workshop_llm_simulation/tree/fd6485c3e9dca24824f40caaae9fdc6045106e5a) · [AlignSurvey 工具包](https://pypi.org/project/alignsurvey/)
