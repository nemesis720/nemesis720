I'm a PhD student at Gauhati University, working on information geometry, optimization and deep learning theory. I started out in chemistry.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./figures/fisher-dark.svg">
  <img width="100%" src="./figures/fisher-light.svg" alt="An SGD path drifts down a narrow tilted valley and settles near the minimum. A solid ellipse follows the tilt of the valley. A dashed ellipse is shorter and has no tilt.">
</picture>

A toy version of what I work on. The line is SGD settling into a minimum. The solid ellipse measures distance there with the full Fisher matrix, and the dashed one keeps only its diagonal, which is the usual shortcut. The shortcut loses the tilt of the valley. ([Code for this figure](./figures/fisher.py))

[LinkedIn](https://www.linkedin.com/in/md-sakir-ahmed-17a334237/), [ORCID](https://orcid.org/0009-0009-7481-0835)

<a name="papers"></a>

## Papers

**[Fisher-Geometric Sharpness, Local SGD Fluctuations, and the Effect of Fisher Diagonalization](https://arxiv.org/abs/2612.43314)**<br>
Md Sakir Ahmed, Kumaresh Sarmah. arXiv preprint, December 2026.

How much does the diagonal shortcut change a curvature measurement? At three CIFAR-10 checkpoints, eigenvalues measured with the full Fisher matrix were off from 1 by 0.0139 on average. With the diagonal, they were off by 161.93. The size of that gap depends heavily on where you look: more than 11,000 times in one subspace, about 3 to 4 times in a random one.

**[Fisher-Geometric Sharpness and the Implicit Bias of SGD toward Flat Minima](https://arxiv.org/abs/2606.20469)**<br>
Md Sakir Ahmed, Kumaresh Sarmah, Hemen Dutta. arXiv preprint, June 2026.

Our first attempt at this question. The December paper revises and replaces its main claim, so read that one first.

**[Advancements in SQL Query Generation Schemes in the Field of Natural Language Processing: A Comprehensive Overview](https://doi.org/10.1007/978-981-96-7742-9_6)**<br>
Md Sakir Ahmed, Abhishek Khajuria, Manas Jyoti Gogoi, Palash Jyoti Goswami, Penugonda Gowri Shankar, Pranjal Barman, Debajit Sarma. ICDEC 2024, Springer, 2026.

A review of methods that turn plain-language questions into SQL, from Seq2SQL to transformers.

**[A Comprehensive Investigation on the Performance of Traditional Machine Learning in Comparison to Deep Learning for Early Cardiovascular Disease Diagnosis](https://doi.org/10.1007/978-981-97-3601-0_4)**<br>
Md. Sakir Ahmed, Gypsy Nandi, Abhijit Bora. NICEDT 2024, Springer.

On a small dataset, Gaussian naive Bayes (88.2% accuracy) slightly beat the best neural network (87.2%).

**[A Comprehensive Approach for Using Hybrid Ensemble Methods for Diabetes Detection](https://doi.org/10.4018/979-8-3693-2260-4.ch001)**<br>
Md Sakir Ahmed, Abhijit Bora. Book chapter, IGI Global, 2024.

Compares single classifiers with a stacked model that learns how to combine them.

<a name="ongoing"></a>

### In progress

- **The MAD paper.** Two ways of measuring curvature around a trained network disagree by direction. I'm working out how to summarize that disagreement.
- **Paraconsistent systems.** How a reasoning system can hold two conflicting statements and still say something useful about everything else.
- **BADDIE GPT.** Whether a small language model stays in character over a long conversation once you cut its numerical precision.

<a name="software"></a>

## Software

<p>
  <a href="https://github.com/nemesis720/pinehold-research"><img width="61%" src="./screenshots/pinehold.webp" alt="Pinehold: a survivor at a stone quarry in the woods on day one"></a>
  <a href="https://github.com/nemesis720/PocketLab"><img width="16.7%" src="./screenshots/pocketlab.webp" alt="PocketLab on a phone: two notebook cells and a plot of a damped signal"></a>
  <a href="https://github.com/nemesis720/paperfin"><img width="18.7%" src="./screenshots/paperfin.webp" alt="PaperFin on a phone: an empty notebook with a low-poly fish"></a>
</p>

**[Pinehold](https://github.com/nemesis720/pinehold-research)** is an offline survival game for desktop and Android. You scavenge, build a shelter before dark, and eventually run a town on its own power grid. I made it with AI assistants, and kept version 7.0.1 as it was so I can study how the design changed along the way.

**[PocketLab](https://github.com/nemesis720/PocketLab)** lets me walk away from my desk while an experiment runs. The notebook runs on a Windows PC (CPU, CUDA or DirectML), and I check plots and run cells from my phone. There's a [phone demo](https://github.com/nemesis720/PocketLab/blob/main/docs/phone-demo.mp4).

**[PaperFin](https://github.com/nemesis720/paperfin)** is a notes app for Android that asks for no permissions and never goes online. There's no backup either, so uninstalling it deletes your notes. [Download 1.2.2](https://github.com/nemesis720/paperfin/releases/tag/1.2.2).

<a name="background"></a>

## Background

<table>
<tr><td>2025 to now</td><td><b>PhD, Electronics and Communication Technology</b>, Gauhati University</td></tr>
<tr><td>Dec 2024 to Dec 2025</td><td><b>Research Assistant</b>, Gauhati University. Lung disease classification from X-rays, image segmentation, app development</td></tr>
<tr><td>Jan to Nov 2024</td><td><b>Research Intern, AI/NLP</b>, TIH, IIT Guwahati. Fine-tuning LLMs with LoRA and QLoRA, evaluation and deployment, predictive analysis of equipment and armaments</td></tr>
<tr><td>Jan to Jun 2024</td><td><b>Web Development Intern</b>, Cognitel. Web apps, plus chatbots and text-to-speech with IBM Watson</td></tr>
<tr><td>2022 to 2024</td><td><b>Master of Computer Applications</b>, Assam Don Bosco University. CGPA 7.69</td></tr>
<tr><td>2019 to 2022</td><td><b>BSc Chemistry (Honours)</b>, Pragjyotish College. CGPA 7.9</td></tr>
</table>

[Certifications](./Certifications/)
