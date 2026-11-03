# University deep learning courses with public exercises

Prepared for Jingchao Liu · Links checked 3 November 2026

**Detailed comparison:** [Toronto CSC421 versus MIT 6.7960](TORONTO_VS_MIT_DEEP_LEARNING.md), including every homework, prerequisite timing, exposition, implementation demands, and verified archive limitations.

**Update after inspecting Toronto 2025:** I now recommend [Toronto CSC413/2516, Winter 2025](https://csc413-w25.notion.site/) as your main Toronto offering, retaining the 2019 prose notes that it explicitly assigns. All three homework PDFs and seven linked notebook URLs were accessible anonymously; some legacy code remains. See the [2025 review and exercise timing](TORONTO_2025_REVIEW.md). The ranking below records the earlier survey; its Toronto 2019 entry is superseded by this recommendation.

## Ranked recommendations with the relaxed requirements

**This is now an explicit recommendation order for Jingchao Liu's current goals:** understanding the mathematics, writing coherent notes, and applying the ideas through substantive exercises. Any textbook is acceptable, and exercises may be PDFs, HTML, notebooks, or GitHub repositories. The remaining requirement is public access to both teaching material and actual assignment instructions.

I weigh exposition and derivation practice first, then the progression of the exercises, modern coverage, and ease of independent study. This is an assessment of the inspected materials, not an institutional ranking or a claim to have completed the assignments. A systems or vision specialist would reasonably choose a different order. The earlier PDF-only list below was a shortlist, not a strict overall ranking.

| Rank | Course | Public notes/slides | Actual public assignments | Why I recommend it / main tradeoff |
| --- | --- | --- | --- | --- |
| **1** | [Toronto CSC421/2516, Winter 2019](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/) | Prose notes plus slides | [Written HW1](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/homeworks/hw1.pdf), [HW2](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/homeworks/hw2.pdf), and programming handouts | Best fit for building your mathematical notes: prose, derivations, and short conceptual exercises. Includes attention and a simplified transformer decoder; older software needs adaptation. |
| **2** | [MIT 6.7960, Fall 2024](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/) | [Lecture PDFs](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/lists/lecture-notes/) | [Five homework PDFs and supporting files](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/lists/homework/) | My first choice for a broad modern course: book chapters, videos, mathematical questions, and implementations. Assumes prior ML; see the detailed comparison for a notebook access gap and archive inconsistency. |
| **3** | [Stanford CS231n, Spring 2026](https://cs231n.stanford.edu/) | [Prose notes](https://cs231n.github.io/) and [lecture slides](https://cs231n.stanford.edu/schedule.html) | [Three HTML assignments with downloadable notebooks](https://cs231n.stanford.edu/assignments.html) | Strong progression from classifiers to trained networks and modern models. Primarily computer vision and coding. |
| **4** | [Toronto CSC413, Winter 2024](https://amfarahmand.github.io/NN-Winter2024/) | Lecture slides and tutorials | [Math HW1](https://amfarahmand.github.io/NN-Winter2024/assignments/math_hw1.pdf), [Math HW2](https://amfarahmand.github.io/NN-Winter2024/assignments/math_hw2.pdf), and linked labs | A more recent alternative to rank 1, retaining written derivations alongside programming. The take-home test is private. |
| **5** | [CMU 11-785, Spring 2020](https://deeplearning.cs.cmu.edu/S20/index.html) | Lecture and recitation slides | [HW1 Part 1](https://deeplearning.cs.cmu.edu/S20/document/homework/Homework_1.pdf) and subsequent handouts | Substantial implementation practice, including constructing network components. Larger workload; historical infrastructure may need adaptation. |
| **6** | [Illinois CS444/ECE494, Fall 2026](https://saurabhg.web.illinois.edu/teaching/cs444/fa2026/schedule.html) | Public lecture PDFs | [Assignment index](https://saurabhg.web.illinois.edu/teaching/cs444/fa2026/assignments.html) and [public assignment repository](https://github.com/s-gupta/dlcv-fa26-mps) | Now qualifies with GitHub allowed; combines mathematical questions with computer vision implementation. The offering is still in progress. |
| **7** | [CMU 10-414/714: Deep Learning Systems, Fall 2026](https://dlsyscourse.org/) | [Slides and implementation notebooks](https://dlsyscourse.org/lectures/) | [Public assignment index](https://dlsyscourse.org/assignments/) and [HW1 repository/notebook](https://github.com/dlsyscourse/hw1) | Excellent follow-on for understanding autodiff and framework internals. Requires systems programming and C++; not my first general DL course recommendation. |
| **8** | [Princeton COS495, Spring 2016](https://www.cs.princeton.edu/courses/archive/spring16/cos495/) | Lecture slides | [HW1](https://www.cs.princeton.edu/courses/archive/spring16/cos495/homework/homework1.pdf), [HW2](https://www.cs.princeton.edu/courses/archive/spring16/cos495/homework/homework2.pdf), and three further PDFs | Useful short mathematical exercises, but much older software and model coverage. |

Ranks 1 and 4 are alternatives from the same course family, not a suggestion to take both. Similarly, ranks 3 and 6 overlap substantially in their computer vision emphasis.

### What the relaxed requirements add

**Stanford CS231n.** The [first assignment](https://cs231n.github.io/assignments2026/assignment1/) starts with image classification and fully connected networks. The [second](https://cs231n.github.io/assignments2026/assignment2/) covers normalization, dropout, CNNs, PyTorch, and recurrent image captioning. The [third](https://cs231n.github.io/assignments2026/assignment3/) covers transformers, self-supervised learning, diffusion, and CLIP/DINO. The instructions link downloadable starter notebooks; the [backpropagation lecture PDF](https://cs231n.stanford.edu/slides/2026/lecture_4.pdf) is public. This combination makes it my preferred coding complement to Toronto. Current lecture videos are enrollment-restricted, but notes, slides, and the inspected assignment pages are public.

**Illinois CS444/ECE494.** The inspected [first assignment](https://github.com/s-gupta/dlcv-fa26-mps/tree/main/mp1) contains actual instructions and a softmax-gradient derivation alongside implementation work. Its format was the reason it missed the earlier PDF-only filter. The [schedule](https://saurabhg.web.illinois.edu/teaching/cs444/fa2026/schedule.html) recommends Bishop and Bishop and Murphy, and supplies lecture PDFs. This is a good choice if you want to retain Bishop as a reference while working through vision applications. As of this check, the final assignment's scheduled release is still in the future; I am not claiming that the entire semester is already available.

**CMU Deep Learning Systems.** This is a different kind of depth: building the machinery that executes neural networks. The [assignment sequence](https://dlsyscourse.org/assignments/) proceeds from a softmax-regression refresher through autodiff, neural network modules, and array backends. The public [HW1 notebook and starter code](https://github.com/dlsyscourse/hw1) provide an actual task, and the [automatic differentiation slides](https://dlsyscourse.org/slides/4-automatic-differentiation.pdf) explain the relevant ideas. Grading uses an enrollment-based service; reading the tasks does not require enrollment. Treat the 2026 course as an ongoing offering and verify later releases when you reach them.

### My suggested choice

After inspecting the newer offering, I would use **Toronto 2025 as the main schedule and exercise source**, retaining **Toronto 2019 for the foundational prose it assigns**. Additional CS231n assignments are optional rather than part of the default workload. If you want one modern course to organize the whole subject, choose **MIT 2024** instead. Choose **CMU Deep Learning Systems later** if implementing autodiff and understanding frameworks becomes a specific goal.

### Candidates whose access remains incomplete

- **Amsterdam:** its [2024 practical repository](https://github.com/uvadlc/uvadlc_practicals_2024) explicitly refers to Canvas PDFs for assignment instructions. The public [tutorial notes](https://uvadlc-notebooks.readthedocs.io/) are useful, but I have not established access to the complete assessed homework. It is not counted in the ranked list.
- **Cornell CS4782, Spring 2026:** [lecture notes](https://courses.cis.cornell.edu/courses/cs4782/2026sp/notes/) are public and the [course page](https://www.cs.cornell.edu/courses/cs4782/2026sp/) describes theoretical and programming homework. I did not find actual public homework handouts in the inspected page; the description alone is insufficient for your requirement.
- **Michigan EECS498, Winter 2022:** I could locate lecture material, but the previously circulated official course-home URL returned 404 during this check. I have not substituted student solution repositories for official assignments.

## Earlier PDF-only survey

The material below preserves the original survey and its direct links. Its numbered entries identify that earlier shortlist; they do not supersede the ranking above. References to the “strict filter” here mean the original requirement for standalone homework PDFs.

The main list includes university course offerings with public lecture notes or slides **and actual homework PDFs**, readable without a university login. Submission systems may require enrollment; that does not prevent reading the linked questions. Older offerings are included deliberately when their materials are more accessible. Textbook use is distinguished from a supplementary recommendation.

**My recommendation:** start with Toronto's 2019 notes and written exercises for mathematical understanding, or its 2024 offering for a more recent syllabus. Use MIT for a broader modern course and CMU for substantial implementation practice. These judgments concern the materials and exercise formats, not a claim to have completed the courses.

## Courses meeting both access requirements

| Course and offering | Textbook connection | Public lecture material | Public homework | Best use |
| --- | --- | --- | --- | --- |
| University of Toronto, CSC421/2516, Winter 2019 | Goodfellow is a suggested reference, with specific chapter readings | Prose notes and slides | Five conceptual/mathematical homework handouts (HW2 includes coding) and four programming assignment handouts linked on the course page | Derivations alongside readable mathematical explanations |
| University of Toronto, CSC413, Winter 2024 | Goodfellow is suggested; Bishop's PRML is a background reference | Slides and tutorial material | Two mathematical homework PDFs; programming labs also linked | A more recent course including transformers and transfer learning |
| MIT, 6.7960 Deep Learning, Fall 2024 | Assigned *Foundations of Computer Vision* chapters and papers; no Bishop/Goodfellow adoption established | Lecture PDFs, videos, and free book chapters | Five homework PDFs; HW4 starter access gap and HW5 year inconsistency described below | Modern architectures, theory, and applications |
| Carnegie Mellon University, 11-785, Spring 2020 | Goodfellow is listed among course textbooks/resources | Lecture and recitation slides | Public PDFs for the main homework parts | Implementing neural network components from scratch |
| Princeton University, COS495, Spring 2016 | Uses a January 2016 draft of Goodfellow; some Bishop PRML readings | Lecture slides | Five homework PDFs | A book-connected introduction with short mathematical exercises |

### 1. Toronto — CSC421/2516: Neural Networks and Deep Learning

[Course page and complete materials index](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/) · Winter 2019 · Roger Grosse and Jimmy Ba

The archive combines prose explanations with separate written and programming work. Its schedule explicitly assigns Goodfellow readings for topics such as optimization and convolutional networks; the book is supplementary rather than required. The [course information handout](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/syllabus.pdf) gives prerequisites and assessment details.

- **Lecture sample:** [Backpropagation notes, PDF](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/readings/L04%20Backpropagation.pdf).
- **Written exercises:** [Homework 1, PDF](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/homeworks/hw1.pdf) and [Homework 2, PDF](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/homeworks/hw2.pdf).
- **Programming sample:** [Assignment 1, PDF](https://www.cs.toronto.edu/~rgrosse/courses/csc421_2019/assignments/assignment1.pdf).

Homework 1 asks for a network implementing a specified rule, backpropagation through a network with a skip connection, and reasoning about zero derivatives under ReLU. It is a good first written set after learning multilayer perceptrons and the chain rule. The course expects previous machine learning, multivariable calculus, and linear algebra.

**Limitation:** this is a 2019 syllabus, although PA3 already includes attention and a simplified transformer decoder. Use a newer course for broader contemporary transformer and diffusion coverage. Starter archives are public, but their legacy dependencies need adaptation; they have not been runtime-tested.

### 2. Toronto — CSC413: Neural Networks and Deep Learning

[Course page, slides, and assignments](https://amfarahmand.github.io/NN-Winter2024/) · Winter 2024 · Amir-massoud Farahmand, Amanjit Singh Kainth, and Robert Wu

Goodfellow is suggested reading, while Bishop's *Pattern Recognition and Machine Learning* appears among background resources. Topics include feedforward networks, CNNs, sequence models, transformers, transfer learning, and generative models. The schedule lists two mathematical homeworks and eight programming labs.

- **Lecture sample:** [Multilayer networks and backpropagation, PDF](https://amfarahmand.github.io/NN-Winter2024/lectures/lec02.pdf).
- **Written exercises:** [Math Homework 1, PDF](https://amfarahmand.github.io/NN-Winter2024/assignments/math_hw1.pdf) and [Math Homework 2, PDF](https://amfarahmand.github.io/NN-Winter2024/assignments/math_hw2.pdf).

Math Homework 1 covers gradients, computation graphs, network dimensions, softmax/cross-entropy derivatives, and vanishing gradients. Attempt its first two questions after multivariable differentiation and the chain rule; continue to the network questions after studying backpropagation and classification losses.

**Limitation:** the take-home test is on Quercus. The public mathematical homework PDFs still meet the exercise requirement; the test is not counted as public material.

### 3. MIT — 6.7960: Deep Learning

[Course archive](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/) · Fall 2024 · Phillip Isola, Sara Beery, and Jeremy Bernstein

This is the strongest modern alternative in this search when public materials matter more than following a particular book. It covers architectures, approximation and generalization, optimization, representation learning, transformers, and generative models. Its [syllabus](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/pages/syllabus/) expects prior probability/statistics and machine learning. Its [required readings](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/pages/readings/) include free *Foundations of Computer Vision* chapters. The original instructor page also recommends Prince’s *Understanding Deep Learning*. It does not appear to follow Bishop or Goodfellow.

- **Lecture collection:** [Lecture PDFs](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/lists/lecture-notes/), including [How to Train a Neural Net, PDF](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/mit6_7960_f24_lec2.pdf).
- **Exercise collection:** [All five homework PDFs and additional files](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/lists/homework/).
- **Direct examples:** [Homework 1, PDF](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/mit6_7960_f24_hw1.pdf) and [Homework 2, PDF](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/mit6_7960_f24_hw2.pdf).

Homework 1 combines questions about ReLU expressivity and backpropagation with a classification implementation. Attempt the written sections after feedforward networks and backpropagation.

**Archive details:** HW1 uses **6.S898**, while OCW catalogs the course as **6.7960**. The currently published HW5 has **Fall 2025** internal headings despite belonging to the Fall 2024 collection; its historical provenance is unclear. The HW4 PDF is public, but its linked starter notebook returned HTTP 404 on anonymous download, and the additional ZIP contains LaTeX/figures rather than a notebook. Other inspected homework notebooks downloaded successfully but have not been executed. Lecture PDFs 22 and 25 are unavailable. See the [detailed comparison](TORONTO_VS_MIT_DEEP_LEARNING.md) for the access checks.

### 4. Carnegie Mellon — 11-785: Introduction to Deep Learning

[Course page, lecture schedule, and homework index](https://deeplearning.cs.cmu.edu/S20/index.html) · Spring 2020

Goodfellow is listed among the course's textbooks/resources. The assignments progress through MLPs, CNNs, recurrent networks, and attention. Their first parts emphasize building components; later applied parts use larger recognition and sequence tasks.

- **Teaching sample:** [Computing Derivatives recitation slides, PDF](https://deeplearning.cs.cmu.edu/S20/document/recitation/recitation-2.pdf). The course index also links the main lecture slides.
- **First assignment:** [Homework 1 Part 1, PDF](https://deeplearning.cs.cmu.edu/S20/document/homework/Homework_1.pdf).
- **Convolution assignment:** [Homework 2 Part 1, PDF](https://deeplearning.cs.cmu.edu/S20/document/homework/HW2_P1.pdf).

Homework 1 builds activations, a softmax cross-entropy loss, linear layers, batch normalization, and an MLP in NumPy without an automatic differentiation framework. It is useful after deriving backpropagation, when you want to check that you can implement the mathematics.

**Limitation:** these are substantial programming handouts rather than predominantly pencil-and-paper sets. The course page links starter archives, but this check establishes access to the handout PDFs, not that every historical dependency, dataset, competition, or grading service still works.

### 5. Princeton — COS495: Introduction to Deep Learning

[Course page and schedule](https://www.cs.princeton.edu/courses/archive/spring16/cos495/) · Spring 2016 · Yingyu Liang

The course references a January 2016 draft of Goodfellow's book and assigns some Bishop PRML reading. It begins with machine learning foundations and proceeds to feedforward networks, backpropagation, regularization, convolutional and recurrent networks, and latent-variable models.

- **Lecture sample:** [Feedforward neural networks, PDF](https://www.cs.princeton.edu/courses/archive/spring16/cos495/slides/DL_lecture1_feedforward.pdf).
- **Problem sets:** [Homework 1](https://www.cs.princeton.edu/courses/archive/spring16/cos495/homework/homework1.pdf), [Homework 2](https://www.cs.princeton.edu/courses/archive/spring16/cos495/homework/homework2.pdf), [Homework 3](https://www.cs.princeton.edu/courses/archive/spring16/cos495/homework/homework3.pdf), [Homework 4](https://www.cs.princeton.edu/courses/archive/spring16/cos495/homework/homework4.pdf), and [Homework 5](https://www.cs.princeton.edu/courses/archive/spring16/cos495/homework/homework5.pdf), all PDFs.

Homework 2 includes probabilistic classification and logistic regression implementation. Homework 3 includes regularization and differentiating a multilayer network. These provide shorter exercises to accompany book reading.

**Limitation:** chapter numbers refer to a draft, and software suggestions are dated. The PDF named `homework3.pdf` is internally headed “Homework 2”; the filename and course schedule identify it as the third handout. All five PDF URLs and the sample lecture PDF returned actual PDF files during verification.

## Additional course with limited public homework coverage

### IIT Madras — CS7015: Deep Learning, January–May 2019

[Course page and schedule](https://www.cse.iitm.ac.in/~miteshk/CS7015_2019.html) · Mitesh M. Khapra

The schedule links lecture handouts, videos, and readings including Goodfellow chapters on regularization and CNNs. It is useful for revisiting the prerequisites and following a gradual introduction to neural networks.

- **Lecture sample:** [Feedforward networks and backpropagation, PDF](https://www.cse.iitm.ac.in/~miteshk/CS7015/Slides/Handout/Lecture4.pdf).
- **Public theory assignments:** [Assignment 1: derivatives and probability, PDF](https://www.cse.iitm.ac.in/~miteshk/CS7015/2019/Assignment1.pdf) and [Assignment 2: linear algebra, PDF](https://www.cse.iitm.ac.in/~miteshk/CS7015/2019/Assignment2.pdf).

**Access qualification:** these two PDFs are real assigned problem sets, but they primarily cover mathematical foundations. The schedule names later programming assignments without download links. Treat this as a prerequisite exercise source, not a verified complete public deep learning assignment sequence.

## Bishop-based options that do not yet meet the strict filter

These are useful leads, but are **not counted as verified matches** for both public lecture materials and public homework PDFs.

| Course | Book connection and accessible material | Why it is outside the main list |
| --- | --- | --- |
| [UC Berkeley CS189/289A, Spring 2026](https://eecs189.org/sp26/) | The [resources page](https://eecs189.org/sp26/resources/) names Bishop and Bishop's *Deep Learning: Foundations and Concepts* as the required book. The schedule has lecture PDFs and written homework links. | Broader machine learning course; written homework links lead to Google Drive folders, and I could not inspect an actual question PDF in this check. Public availability of the questions remains unverified. |
| [Illinois CS444/ECE494, Fall 2026](https://saurabhg.web.illinois.edu/teaching/cs444/fa2026/schedule.html) | Recommends Bishop and Bishop alongside Murphy; lecture PDFs are public. The [assignment index](https://saurabhg.web.illinois.edu/teaching/cs444/fa2026/assignments.html) links public GitHub materials. | The inspected [first assignment](https://github.com/s-gupta/dlcv-fa26-mps/tree/main/mp1) presents questions in a repository README rather than a standalone question PDF. It is a useful option if that format is acceptable. |

For a dedicated deep learning course with both Goodfellow and Bishop **PRML** readings, [Pittsburgh CS1678/2078, Spring 2024](https://people.cs.pitt.edu/~kovashka/cs1678_sp24/) is also worth considering. Its [Homework 1 questions](https://people.cs.pitt.edu/~kovashka/cs1678_sp24/hw1.html) are public HTML and explicitly use Bishop Chapter 5, but its starter file is on Canvas. It is therefore not presented as a full match for the PDF requirement.

## Choosing a starting point

1. **For mathematical notes and derivations:** Toronto 2019, using the prose notes before the corresponding written homework. Toronto 2024 Math Homework 1 is another clear starting exercise set.
2. **For a modern course with public PDFs:** MIT 2024. Use Bishop or Goodfellow as a parallel reference; the course is not established here as following either book.
3. **For implementation depth:** CMU 2020, beginning with Homework 1 Part 1 after studying backpropagation.
4. **For close book-based practice:** Princeton 2016, allowing for draft chapter numbering and older software.
5. **If following Bishop's newer book is decisive:** investigate Berkeley CS189 first, or relax the standalone-PDF preference for Illinois CS444's public repository assignments.

The official book sites are [Goodfellow, Bengio, and Courville: *Deep Learning*](https://www.deeplearningbook.org/) and [Bishop and Bishop: *Deep Learning: Foundations and Concepts*](https://www.bishopbook.com/). Bishop's newer deep learning book and his earlier *Pattern Recognition and Machine Learning* are different resources; the distinction is preserved above.
