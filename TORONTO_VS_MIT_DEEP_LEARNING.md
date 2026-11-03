# Toronto CSC421 versus MIT 6.7960: a detailed comparison

Prepared for Jingchao Liu · Materials checked 3 November 2026

**Subsequent update:** the [Toronto 2025 review](TORONTO_2025_REVIEW.md) changes my preferred Toronto offering to **2025**, using its assigned 2019 prose notes as a companion. The comparison below specifically concerns the 2019 archive and MIT; its version recommendation predates that review.

## Recommendation

**For the way you currently study, I would choose Toronto CSC421/2516 (Winter 2019) first. If you want a single course to take you through a broad modern deep-learning curriculum, I would choose MIT 6.7960 (the Fall 2024 OCW collection).** These are different recommendations because your immediate goal—understanding mechanisms carefully enough to write your own mathematical exposition—is narrower than learning the contemporary field in one course.

The closer inspection strengthens MIT's case considerably. It has readable book chapters alongside its slides, substantial mathematical exercises, and a stronger connection between theory and experimental investigation than my earlier summary conveyed. Toronto's advantage is the continuity of its explanations and the size of its conceptual exercise units; MIT's advantage is the scope of what you understand and implement by the end.

I would keep Toronto first for your present study style, but the margin is small. If you particularly want to implement transformers and diffusion soon, choose MIT directly and use Toronto's backpropagation and optimization notes when you need a slower explanation. Do not complete both courses in parallel.

**Scope of this review.** I inspected all five homework handouts from each course, Toronto's four programming handouts and starter archives, selected Toronto prose notes and MIT lecture PDFs, MIT's assigned reading index, project guidance, and the accessible linked notebooks. I checked public downloads without university enrollment. I did not watch the lecture series, execute the starter code, or train the models. Judgments about pedagogical fit and relative workload below are assessments of those materials, not completion reports or runtime benchmarks.

## The important differences

| Question | Toronto CSC421/2516, Winter 2019 | MIT 6.7960, Fall 2024 OCW collection |
| --- | --- | --- |
| What organizes the learning? | A sequence of compact prose explanations, with slides and tutorials. | Lectures, slides, assigned book chapters and papers, integrated homework, and a research project. |
| What is especially good? | Reconstructing the mechanism: computation graphs, backpropagation, optimization, regularization, and sequence models. | Connecting mathematical models with architecture choices, controlled experiments, and contemporary representations and generative models. |
| Is there serious mathematics? | Yes: derivations, constructive examples, probabilistic identities, and reasoning about algorithms. | Yes: expressivity, dual norms, spectral geometry, graph expressivity, contrastive objectives, and generative-model calculations. |
| What are the exercises like? | Five short conceptual/mathematical sets, including coding in HW2; four larger programming assignments. | Five larger mixed sets combining mathematics, implementation, interpretation, and experiments. |
| What about modern architectures? | Attention and a simplified transformer decoder already appear in PA3; the overall emphasis reflects 2019. | Full transformer implementation, vision and language applications, contrastive learning, diffusion, and additional modern lecture topics. |
| Which is easier to divide into small study sessions? | Toronto, particularly its written exercises. | MIT requires more deliberate splitting within each homework. |
| What is the practical friction? | Public starter archives, but substantial software aging. | More recent notebooks, but GPU assumptions, some complicated dependencies, and one unavailable notebook link. |
| Which supports a substantial concluding investigation? | The graduate course includes a project, but that is not the defining feature of this recommendation. | Public research-blog project instructions provide a particularly useful framework. |

The course structures are documented in the [Toronto materials index](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/) and [MIT OCW archive](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/). The assignment comparisons below supply the evidence behind the judgments.

## 1. Exposition: Toronto has the more continuous mathematical narrative

Toronto's [backpropagation notes](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/readings/L04%20Backpropagation.pdf) illustrate why I recommended it for you. They begin with an explicit scalar loss, expose the repeated work in a direct chain-rule calculation, introduce a computation graph, and develop reverse accumulation before moving to vectorized networks. An appendix discusses the subtle issue that a partial derivative depends on which quantities are treated as independent.

That progression matches the questions you have been asking in your analysis notes: What is the setup? Why introduce this construction? Which derivative is being taken? How does the displayed matrix correspond to the underlying equations? It gives you a connected explanation to adapt, rather than requiring you to reconstruct all the transitions between slides.

The [automatic differentiation notes](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/readings/L06%20Automatic%20Differentiation.pdf) then distinguish numerical, symbolic, and automatic differentiation and explain how local derivative operations compose. This is a useful bridge from the mathematical chain rule to what a framework actually computes.

**MIT is much stronger on prose than “a slide-based course” suggests.** Its required reading includes free chapters of *Foundations of Computer Vision*, including gradient-based learning and backpropagation. The [backpropagation chapter](https://visionbook.mit.edu/backpropagation.html) provides a substantial prose treatment of composition and derivative propagation. The [reading schedule](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/pages/readings/) makes these chapters part of the intended course, not an unrelated supplement I am proposing.

The distinction is therefore continuity and navigation: Toronto's notes form a particularly natural reading sequence; MIT asks you to move among lectures, chapters, and papers. That can be productive, but it places more responsibility on you to synthesize the exposition.

Neither course is an analysis text with every mathematical claim developed as a theorem and proof. Both combine formal arguments, geometric explanations, empirical observations, and engineering practice. Your notes should retain those distinctions.

## 2. Mathematics: different kinds of depth

Toronto often isolates one mechanism in a small model. Its [HW3](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/homeworks/hw3.pdf), for example, studies dropout in linear regression through expectations and variances, then asks for a hand-designed recurrent network for binary addition. These are compact problems with consequences beyond the toy setting: what stochastic regularization does to an objective, and what a recurrent state can represent.

Its [HW4](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/homeworks/hw4.pdf) includes reversing a momentum update and computing the determinant of its Jacobian. This is an unusually direct connection to your current multivariable calculus work. The exercise turns an optimization algorithm into a map on a state space and asks you to understand its structure.

MIT's [HW2](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/mit6_7960_f24_hw2.pdf) develops a broader geometric viewpoint: steepest descent under different norm constraints, matrix norms and singular values, and implications for optimization across network widths. It also asks what graph neural networks can and cannot distinguish. Some arguments are substantially more demanding than ordinary backpropagation; the particularly difficult spectral trace inequality is marked optional.

MIT's [HW4](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/mit6_7960_f24_hw4.pdf) combines geometric analysis of a specified contrastive-learning setting with experiments on representations. Its formal conclusions depend on that setting's assumptions; they should not be promoted to universal guarantees about every contrastive model.

**My assessment:** Toronto provides more convenient individual exercises for consolidating a mathematical idea. MIT asks you to connect more ideas within one assignment. MIT is not a mathematically lightweight alternative, and Toronto's age does not make its exercises elementary.

## 3. Toronto: what you would actually do

### The five conceptual/mathematical sets

| Set | Main work | Attempt after |
| --- | --- | --- |
| [HW1](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/homeworks/hw1.pdf) | Construct a threshold network that sorts four inputs; differentiate a network with a skip connection; reason about zero ReLU derivatives. | Threshold units, multilayer networks, and computation-graph backpropagation. |
| [HW2](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/homeworks/hw2.pdf) | Differentiate through gradient descent for meta-learning using supplied Autograd code; analyze limiting cases and a scaling property of Adam. | Automatic differentiation, SGD, momentum, RMSProp, and Adam. This is not entirely paper-only. |
| [HW3](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/homeworks/hw3.pdf) | Analyze dropout in linear regression; construct an RNN that performs binary addition. | Expectations and variance, dropout, and basic recurrent state updates. |
| [HW4](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/homeworks/hw4.pdf) | Derive scalar LSTM backpropagation; compare multidimensional RNN computation and parallelism; reverse momentum updates and compute a Jacobian determinant. | RNNs/LSTMs, computational complexity, and the relevant invertible-map discussion. |
| [HW5](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/homeworks/hw5.pdf) | Variational identities, Gaussian KL calculations, and reparameterization derivatives. | Conditional probability, latent-variable models, variational inference, and reparameterization. |

The exercises are short enough that an individual problem can anchor a study session, although short statements can still require substantial thought. In particular, do not attempt the entire second or fourth set merely because you have learned the ordinary chain rule.

### The four programming assignments

| Assignment | Concrete task | What makes it educational |
| --- | --- | --- |
| [PA1: word representations](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/assignments/assignment1.pdf) | Implement derivatives for a feedforward language model in NumPy; train and inspect word embeddings. | Connects your derivation to vectorized code and a finite-difference gradient checker. Neighbor inspection also exposes the difference between distributional similarity and intuitive semantic similarity. |
| [PA2: image colourization](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/assignments/assignment2.pdf) | Compare regression and colour classification, build CNNs and skip connections, investigate super-resolution and activations. | Requires interpreting architectural and objective choices, rather than reporting one accuracy number. |
| [PA3: sequence translation](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/assignments/assignment3.pdf) | Translate English words into Pig Latin with GRUs, attention, and a simplified transformer decoder; examine behavior and attention. | Compares sequence mechanisms on a manageable task and raises training-versus-generation differences. The transformer component does not amount to a full modern GPT training pipeline. |
| [PA4: generative models](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/assignments/assignment4.pdf) | Build DCGAN and CycleGAN components for emoji generation and unpaired style translation; investigate cycle consistency. | Uses ablations and visual evidence to connect a loss term to model behavior. |

Toronto therefore offers more than derivations. Its programming tasks already include comparisons, failure analysis, and ablations. The strongest reason to choose MIT is the different scope and integration of its curriculum, rather than the mere presence of experiments.

## 4. MIT: what you would actually do

| Set | Main work | Learning demands |
| --- | --- | --- |
| [HW1: networks and training](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/mit6_7960_f24_hw1.pdf) | ReLU expressivity and backpropagation, followed by manual layer/loss derivatives using PyTorch tensors and CIFAR-10 experiments. | You must understand derivatives rather than delegate the whole exercise to autograd; then connect training curves and augmentation to the model. |
| [HW2: optimization and architectures](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/mit6_7960_f24_hw2.pdf) | Norm-based optimization and width scaling; MLP/CNN comparisons; GNN expressivity and molecular prediction. | The largest early jump in mathematical breadth. Split its optimization, CNN, and GNN sections into separate study units. |
| [HW3: transformers](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/mit6_7960_f24_hw3.pdf) | Compare recurrence and attention; implement attention, masking, and transformer components; train a ViT on CIFAR-10 and a causal language model on Shakespeare. | Substantial coding plus tensor-shape, computational-complexity, tokenization, and generation reasoning. KV caching and sampling also appear conceptually. |
| [HW4: representation learning](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/mit6_7960_f24_hw4.pdf) | Analyze contrastive geometry and compare representation objectives and augmentations on synthetic shapes with controlled factors. | Learn to ask what information an objective preserves, and distinguish training reconstruction from generalization. The linked starter notebook was unavailable in the access check below. |
| [HW5: generative models](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/mit6_7960_f24_hw5.pdf) | Interpret and implement a VAE; derive forward diffusion quantities and denoising objectives; implement and inspect generation. | Needs Gaussian probability, KL divergence, latent-variable reasoning, and implementation. The currently published handout has a year inconsistency, described below. |

This is the most persuasive case for MIT: it trains a repeated pattern of **mathematical model → implementation → evidence → interpretation**. That is especially useful if you want your learning eventually to support independent AI investigations.

The homework counts obscure the difference in scale. Toronto has five conceptual sets plus four programming assignments; MIT combines those modes in five larger sets. Five versus nine is not a meaningful workload comparison. I would expect MIT to require longer uninterrupted implementation sessions, but I have not measured completion times for either course.

## 5. Modern coverage and books

Toronto's 2019 course already teaches attention and includes transformer work in PA3. Calling it a pre-transformer course would be inaccurate. Its recurrent models, GANs, and reinforcement learning nevertheless reflect a different emphasis from the present curriculum.

MIT's [lecture collection](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/lists/lecture-notes/) extends through representation learning, diffusion, graph networks, transfer and distribution shift, scaling, and language-model adaptation. Its [language-model lecture](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/mit6_7960_f24_lec21.pdf) discusses prompting, instruction tuning, RLHF, and DPO. These lecture topics should not be confused with assignments to train industrial-scale language models.

Neither course needs to follow Bishop chapter by chapter to meet your revised requirements. Toronto suggests Goodfellow as a reference and assigns selected readings. MIT assigns *Foundations of Computer Vision* chapters and papers; its [original Fall 2024 course page](https://phillipi.github.io/6.7960/) also recommends Simon Prince's *Understanding Deep Learning* as a comprehensive reference. MIT's book title should not be taken to mean that the course is restricted to vision: the language-model assignment is substantial.

If following one book continuously becomes the priority again, these courses are best understood as course-led curricula with book support.

## 6. Public access and software: important qualifications

I checked the linked starter files themselves, not just whether a course page contained an assignment title. These findings describe access on the check date and do not establish that all code runs successfully today.

| Item | Result of anonymous access / file inspection |
| --- | --- |
| Toronto [PA1](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/assignments/a1-code.zip), [PA2](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/assignments/a2-code.zip), [PA3](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/assignments/a3-code.zip), [PA4](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/assignments/a4-code.zip) starter ZIPs | All four downloaded successfully and contain actual starter files. PA1 includes data and a gradient checker. |
| Toronto software | Later notebooks pin `Pillow==4.0.0`; some use `scipy.misc.imsave`, `Variable`, and other legacy patterns. Handouts include Python 2 / old PyTorch references. Expect porting work; I have not tested its extent. |
| MIT HW1, HW2, HW3, HW5 notebooks | The links in the handouts yielded actual notebook JSON anonymously: one HW1 notebook, three HW2 notebooks, one HW3 notebook, and one HW5 notebook. |
| MIT HW4 notebook | The [linked Drive file](https://drive.google.com/file/d/1DsXwdehCKs9j3NtU5_Ly3cZM1tRSlSfv/view?usp=sharing) returned HTTP 404 on anonymous download. That establishes an access problem, not whether the file was deleted or permission-restricted. Its PDF remains public. |
| MIT additional ZIP files | The inspected [HW4 ZIP](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/mit6_7960_f24_hw4-tex.zip) and [HW5 ZIP](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/mit6_7960_f24_hw5.zip) contain LaTeX and figures, not replacement starter notebooks. |
| MIT software | Downloaded notebooks include hard-coded `.cuda()` calls. The GNN exercise has additional compiled/scientific dependencies. This is not a verified Mac/CPU workflow; use a compatible GPU environment or adapt device handling. |
| MIT archive consistency | The current [HW5 PDF](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/mit6_7960_f24_hw5.pdf) says **Fall 2025** in its internal headings, while the OCW collection, filename, and footer identify Fall 2024. I cannot establish whether this is a labeling error or a replacement handout. HW1 also uses the number 6.S898. |

Toronto's code aging is a recurring implementation concern; MIT's inaccessible HW4 notebook is a specific gap. Neither invalidates the public mathematical questions. Neither archive should be described as a fully verified, turnkey self-study package.

## 7. Videos, feedback, and the concluding project

MIT offers a substantial [lecture video collection](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/video_galleries/lecture-videos/), useful when a visual explanation or demonstration helps. The archive identifies missing material: lecture 22's video and lecture PDFs 22 and 25. Toronto lists teaching materials and external video references, but I did not establish a complete recording series synchronized with this exact 2019 offering.

Neither public archive supplies enrollment-based marking or individual feedback. Toronto's first programming assignment provides a useful gradient checker; that validates local derivatives, not an entire mathematical explanation. MIT's [homework index](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/lists/homework/) lists a HW5 solution document, but I did not establish official solutions for every homework. A notebook running without errors is not enough to validate conclusions about representations or generalization.

MIT's [final project](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/pages/final-project/) asks for experiments and analysis written as a research blog. Its guidance suggests approximately 2,000–3,000 words and 4–6 figures, with an estimated 36 hours per participant. These are the course's expectations, not a promise about how long independent work will take. This format fits a useful eventual outcome for you: a clear mathematical explanation supported by a focused experiment and honest limitations.

For example, a later investigation could examine which attributes survive different augmentation choices, connecting a representation objective to controlled evidence. That is a suggested direction, not an assigned exercise number or a claim that you have completed the necessary background.

## 8. What you need before starting

Both are subsequent ML courses rather than introductions to all of mathematics and machine learning. See the [Toronto syllabus](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/syllabus.pdf) and [MIT syllabus](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/pages/syllabus/).

Your work on Jacobians, the chain rule, Taylor expansion, and gradient descent is directly relevant. It does not by itself establish readiness for every assignment. The other important foundations are:

- **Linear algebra:** matrix shapes and multiplication, inner products, norms, eigenvalues, and eventually singular values. MIT HW2 makes the latter especially important.
- **Probability:** expectations, conditional probability, Gaussian distributions, likelihood, and eventually entropy and KL divergence. Generative-model exercises need more of this than the early network exercises.
- **Basic ML:** training/validation/test separation, regression and classification, losses, overfitting, and regularization.
- **Programming:** vectorized NumPy, tensor operations, debugging shapes, and interpreting training curves.

You do not need to finish measure theory, topology, or the implicit function theorem before starting. Continue those subjects for their own mathematical value; they need not become barriers to the first deep-learning exercises.

A useful readiness check, of my own design rather than an official assignment, is whether you can derive the gradient of a small affine–nonlinearity–loss composition, check all matrix dimensions, explain what a validation set is for, and implement a vectorized parameter update. Missing one item suggests a targeted review, not restarting all prerequisite subjects.

## 9. A concrete choice for your study

### My preferred route for you now: Toronto as the main course

Begin with its multilayer-network, backpropagation, autodiff, and optimization notes. Attempt HW1 after backpropagation; begin PA1 once you can derive its gradients. Keep HW2 until you understand differentiating through a learning procedure and the optimizer definitions. Follow the remaining prerequisites in the exercise table instead of treating every nearby assignment as immediately approachable.

For your notebook, organize each topic around the mathematical object, the mechanism, a small worked example, and the exercise that tests it. Record experimental observations separately from proved statements. This makes Toronto's strength useful without turning your notes into a transcript of the course.

Before the later programming assignments, assess the actual porting burden. If maintaining legacy code starts displacing the learning, use MIT's corresponding public assignment as an alternative. Do not turn software archaeology into a prerequisite for understanding a CNN.

### When I would choose MIT instead

Choose MIT now if your priority is to finish one coherent course with implemented transformers, representation learning, and diffusion, and you are comfortable learning from several forms of material. Use its required book chapters as the prose backbone. Split HW2 by topic, reserve substantial coding sessions for HW3, and resolve the HW4 starter gap before scheduling its programming component. Toronto's backpropagation, autodiff, and optimization notes can serve as occasional references; there is no need to add all nine Toronto assignments.

If you are still evenly divided, compare the same concept once: read Toronto's backpropagation notes and MIT's assigned backpropagation chapter, then inspect the backpropagation portions of both HW1s. That is enough to judge explanatory fit without committing to two courses. The practical decision is whether Toronto's continuous exposition materially improves your understanding, or MIT's book-plus-lecture structure already gives you that support.

**My recommendation remains Toronto for your immediate mathematical study; MIT wins if modern breadth and one complete implementation sequence matter more.** MIT's prose readings and mathematical homework make this a much closer decision than the earlier ranking alone suggested.
