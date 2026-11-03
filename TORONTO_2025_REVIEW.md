# Toronto CSC413/2516, Winter 2025: should you switch from 2019?

Prepared for Jingchao Liu · Checked 3 November 2026

**Yes: I recommend using the 2025 offering as your main course schedule and assignment sequence, while continuing to read Roger Grosse's 2019 prose notes.** This changes my earlier recommendation about which Toronto offering to follow. The important discovery is that the newer course itself assigns those older notes for several foundational topics. Your reading so far remains useful.

This is a review of the public course materials, not a report of completing the assignments. I downloaded and inspected all three homework PDFs, checked their linked notebooks anonymously, inspected selected lecture pages, and read the updated transformer and LLM slides. I did not execute the notebooks or watch recordings.

## The continuity is stronger than the dates suggest

Roger Grosse teaches one section alongside Alice Gao and Nikita Dhawan. The course retains prerequisites in introductory ML, multivariable calculus, and linear algebra. Recordings are directed to the OCCS Student App; I did not establish a public video collection. See the [course homepage](https://csc413-w25.notion.site/) and [university syllabus PDF](https://www.cs.toronto.edu/dcs/ugdocs/course-outlines/2025/Winter/CSC413H1S-Winter2025.pdf).

The [week 2 page](https://csc413-w25.notion.site/152946d7006c80d096dceffa7bb03089) links directly to the **same 2019 PDFs** for multilayer perceptrons and backpropagation. The [week 3 page](https://csc413-w25.notion.site/156946d7006c80faa219d9b4b73483f5) similarly links the 2019 distributed-representation and autodiff notes. Assignment 2 explicitly refers back to the 2019 optimization notes.

Consequently, there is no need to restart your notes or discard your explanations. Use the newer course to decide what to study next; retain the older prose where it supplies the detailed mathematical narrative you like. I did not find evidence of an entirely rewritten 2025 prose textbook covering every later topic.

## What changes in the learning sequence

| Aspect | 2019 offering | 2025 offering | Implication for you |
| --- | --- | --- | --- |
| Foundational exposition | Roger's prose notes and slides. | Early lecture pages reuse those notes and supply slides from different instructors. | Keep the prose you have started; choose one instructor's slide sequence for continuity. |
| Assessment structure | Five conceptual homework sets plus four programming assignments. | Three larger assignments, each combining mathematical and programming work. | Split by topic rather than treating each assignment as one sitting. |
| First implementation | Feedforward word-prediction model and embeddings. | Logistic regression and an MLP implemented through a small modular network library. | A particularly natural connection to your recent calculus and gradient-descent work. |
| CNN task | Colourization, with additional variants. | Colourization using pooling/upsampling, strided/transposed convolution, and skip connections. | The task is retained and developed, rather than replaced with an unrelated project. |
| Sequence task | GRUs, attention, and a simplified transformer decoder. | Transformer encoder–decoder and decoder-only translation, scaling experiments, pretrained BERT, and CLIP. | A clearer route from foundational networks to contemporary model use. |
| Software | Significant legacy dependencies. | Some updated resources, but legacy code remains. | Do not assume “2025” means every notebook runs unchanged today. |

The 2019 structure is documented in its [materials index](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/). The 2025 assignment details below come from the actual handouts, not just the syllabus descriptions.

## The assignments and when to attempt them

### Assignment 1: regression, backpropagation, and network construction

The written work covers under- and overparameterized linear regression, the solution selected by gradient descent from zero initialization, noisy-target calculations, a branched computation graph, efficient per-example gradient norms, and constructing a sorting network. An optional section introduces Jacobian–vector and vector–Jacobian products.

The programming work implements logistic regression and an MLP through a small modular neural-network library. This makes the chain rule visible in code, rather than allowing a framework to supply all the derivatives.

**Suggested timing:** attempt §1 after linear regression, matrix differentiation, and gradient descent; the noisy-target question also needs expectations and variance. Attempt §2 after backpropagation, and §3 after multilayer perceptrons. Begin the programming part once you can derive the relevant loss gradients and track array dimensions. Leave optional §2.3 until the ordinary backward pass is comfortable.

[Assignment 1 on the course page](https://csc413-w25.notion.site/#185946d7006c80a8bcd3ec3d40db0c75) · [Starter notebook](https://colab.research.google.com/drive/1KO8oM96m660QEKVswcwwyPCd23F-badE)

### Assignment 2: optimization choices and computational resources

The written questions revisit the minimum-norm solution under SGD and adaptive methods, differentiate a training objective with respect to the learning rate, compare weight decay with L2 regularization, and investigate batch size and resource tradeoffs. The programming component uses CNNs for image colourization and compares architectural choices.

**Suggested timing:** attempt §1 after SGD and RMSProp; §2 after understanding differentiation through an update and regularization. Attempt §3 after optimization noise, conditioning, and the course's scaling discussion. Begin the CNN implementation after learning convolution, pooling, upsampling, and transposed convolution.

I particularly like the continuity with Assignment 1: the same regression problem becomes a setting for asking how the optimizer affects which solution is reached. Preserve the explicit convergence assumptions when recording conclusions.

[Assignment 2 on the course page](https://csc413-w25.notion.site/#1ab946d7006c80a4bb7be739ec6a66b9) · [Colourization notebook](https://colab.research.google.com/drive/1gTvOQ9nvIufcD8IPosd_7F6JDkrz1VBq?usp=sharing)

### Assignment 3: attention, transformers, scaling, and pretrained models

The written section studies gradient propagation, singular-value bounds, and how relative attention can approximate convolution and pooling. Programming includes transformer translation into Pig Latin, a decoder-only model, compute-versus-model-size experiments, BERT classification and fine-tuning comparisons, and CLIP prompting. These are small educational models and experiments, not industrial-scale LLM training.

**Suggested timing:** attempt §1.1 after recurrent gradients, §1.2 after singular values and operator norms, and §1.3 after attention and positional information. Begin §2 after the transformer lecture, returning to its scaling experiments after the LLM/scaling material. Attempt §3 after pretraining and fine-tuning, and §4 after learning CLIP's image–text comparison mechanism.

This is a broad assignment. Translation, scaling, BERT, and CLIP should be separate study units. It is the strongest reason to prefer the newer exercise sequence.

[Assignment 3 on the course page](https://csc413-w25.notion.site/#1c8946d7006c80a486afe99ec5cb219b) · [Translation notebook](https://colab.research.google.com/drive/1EasmqdV4sLHscn6-8aqtJPasFa6YHpKt?usp=sharing) · [BERT notebook](https://colab.research.google.com/drive/1fGlrDODomFdZ8r_uzSSuH-57jvUaHB9x?usp=sharing) · [CLIP notebook](https://colab.research.google.com/drive/1OOMGiyjGN6wELBhTnMo72aXYA5zLVPoJ?usp=sharing)

## What I verified about access and software

All three homework PDFs downloaded without authentication. Seven linked notebook URLs yielded actual notebook JSON anonymously: the polynomial-regression illustration, the Assignment 1 implementation, colourization, translation, two BERT notebook links, and CLIP. This verifies access, not correctness or successful execution; the two BERT links contain closely related material.

Some older implementation patterns remain. The colourization notebook calls `scipy.misc.imsave`; the translation notebook uses `Variable` and CUDA-specific operations; CLIP also has explicit `.cuda()` calls. BERT installs an unpinned upgrade of `transformers`, which does not establish compatibility with every subsequent library version. These observations qualify any claim that the archive is ready to run without changes. I have not tested data/model downloads or measured training times.

For PDFs hosted as Notion attachments, use the course page's download buttons. The links above point to the relevant attachment blocks; temporary signed download URLs are deliberately omitted. A simple text extraction of the homepage omitted much of the schedule and homework, but the public Notion content endpoints exposed the linked resources without an account. The university syllabus is an early snapshot; use the live handouts for exercise content and revisions.

## Does this change the MIT comparison?

It removes much of the earlier tradeoff between Toronto's readable foundations and newer model exposure. The [2025 transformer lecture](https://csc413-w25.notion.site/156946d7006c800ea830e9f8a282502c) and [LLM lecture](https://csc413-w25.notion.site/156946d7006c80eb9b60fb6364bb0921) have substantive updated slides. Roger's LLM slides cover scaling trends, efficient attention, numerical efficiency, and distributed training. The assignments add practical exposure to pretrained language and image–text models.

MIT retains its own advantages, including public lecture videos, its representation-learning exercise, the published VAE/diffusion handout, and its research-blog project framework. The inspected Toronto assignments do not provide an equivalent diffusion implementation. Similar lecture topics should not be mistaken for identical exercise coverage.

**For you, I would now choose Toronto 2025 as the main course and keep Toronto 2019 as its prose companion.** Retain selected 2019 exercises when they test an idea missing from the newer assignments; do not automatically add the entire older workload. This preserves the explanation style that motivated your choice while giving your subsequent learning a more current direction.
