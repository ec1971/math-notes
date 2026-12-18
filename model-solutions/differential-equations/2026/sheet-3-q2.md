# Differential Equations — Sheet 3, Question 2 (Michaelmas 2026)

Selected model solution — Jingchao Liu's study notes.

Let $y_1,y_2$ solve $y''+p(x)y'+q(x)y=0$. By definition,
$$W=y_1y_2'-y_1'y_2.$$
On an interval where $y_1\ne0$, this gives
$$y_2'-\frac{y_1'}{y_1}y_2=\frac{W}{y_1}.$$
Dividing by $y_1$ yields
$$\frac{d}{dx}\left(\frac{y_2}{y_1}\right)=\frac{W}{y_1^2}.$$
Integrating and discarding a multiple of the known solution $y_1$, we may take
$$y_2(x)=y_1(x)\int_{x_0}^x\frac{W(t)}{y_1(t)^2}\,dt.$$

Differentiating the Wronskian and using the differential equation,
$$
\begin{aligned}
W'&=y_1y_2''-y_1''y_2\\
&=y_1(-py_2'-qy_2)-y_2(-py_1'-qy_1)\\
&=-pW.
\end{aligned}
$$
Hence $W'+pW=0$.

For the equation
$$xy''-(1-x^2)y'-(1+x)y=0,$$
substitution of $y_1=1-x$ gives $(1-x^2)-(1+x)(1-x)=0$, so $y_1$ is a solution.

For $x\ne0$, the equation in standard form has $p(x)=x-1/x$. Thus
$$W'=\left(\frac1x-x\right)W,$$
and on either side of zero,
$$W(x)=Ax e^{-x^2/2}.$$

Although $p$ is singular at zero, $W/y_1^2$ extends smoothly to zero when we choose the same constant $A$ on both sides. Taking $x_0=0$ in the integral representation, we obtain, for $|x|<1$,
$$y_2(x)=A(1-x)\int_0^x\frac{te^{-t^2/2}}{(1-t)^2}\,dt.$$
This smooth function solves the original equation away from zero, and hence also at zero by continuity.

Expanding the integrand,
$$
\begin{aligned}
\frac{te^{-t^2/2}}{(1-t)^2}
&=t(1-\tfrac12t^2+O(t^4))(1+2t+3t^2+O(t^3))\\
&=t+2t^2+\tfrac52t^3+O(t^4).
\end{aligned}
$$
Therefore
$$
\begin{aligned}
y_2(x)&=A(1-x)\left(\frac{x^2}{2}+\frac{2x^3}{3}+\frac{5x^4}{8}+O(x^5)\right)\\
&=A\left(\frac{x^2}{2}+\frac{x^3}{6}-\frac{x^4}{24}+O(x^5)\right).
\end{aligned}
$$
We have $y_2(0)=0$ and $y_2''(0)=A$. Hence $A=1$, giving
$$\boxed{y_2(x)=\frac{x^2}{2}+\frac{x^3}{6}-\frac{x^4}{24}+O(x^5).}$$

Since $y_1(0)=1$, whereas $y_2(0)=0$ and $y_2\not\equiv0$, the solutions are linearly independent.
