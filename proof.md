# How localized must a growing Eulerian perturbation be?

## Result for PC-12244

There is a threshold test for the maximal Eulerian Lyapunov exponent that uses the spatial structure of the *normalized perturbation*. For prescribed forcing, growth above one inverse mean Kolmogorov time requires the time-averaged spatial fourth moment of the normalized perturbation to exceed **three**, even before allowing for viscous damping. There is a stronger test using a projection of the perturbation stress. I give both tests and prove sharpness of the instantaneous production constant under the two incompressibility constraints. This last statement is kinematic. It does not show that solutions of a turbulent evolution saturate the bound.

## Growth budget and tests

Use a three-dimensional periodic box, with spatial average $\langle\cdot\rangle$, volume-normalized norms and time average $\overline{\cdot}$ over a common interval. Assume smooth incompressible Navier–Stokes evolution and a nonzero divergence-free tangent $v$. The formulas also hold for the corresponding orthogonal Fourier Galerkin dynamics with the exact projected nonlinearity. Put
$$
w=v/\|v\|_2,\quad I(t)=\langle|w|^4\rangle,\quad
G(t)=\|\nabla w\|_2^2,\quad
b(t)=\langle w\cdot DF[u]w\rangle .
$$
Here $F$ is the body force, differentiable in the velocity state, with $b=0$ for forcing prescribed independently of the velocity and common to the two trajectories. Define the deviatoric stress
$$
Q=w\otimes w-|w|^2\mathsf 1/3
$$
and let $\Pi$ be the orthogonal projection on the closed space of periodic divergence-free symmetric gradients. Explicitly this is the space of strains $S(u)=(\nabla u+\nabla u^\top)/2$ of divergence-free velocities in $H^1$. Closedness follows from $\|S(u)\|_2^2=\|\nabla u\|_2^2/2$ by integration by parts and the Poincaré inequality after removing the mean. Set
$$
B(t)=\frac12\|\Pi Q\|_2^2
=\frac{I(t)}{3}-\frac12\|(1-\Pi)Q\|_2^2.
$$
The last equality uses $|Q|^2=2|w|^4/3$. For $k\ne0$ write $n=k/|k|$. The strain subspace at $k$ is $\{n\otimes a+a\otimes n:a\cdot n=0\}$. Its projector sends a symmetric tensor $M$ to $n\otimes c+c\otimes n$ where $c=(\mathsf 1-n\otimes n)Mn$. At zero the projector vanishes. Thus
$$
B=\sum_{k\ne0}|(\mathsf 1-n\otimes n)\widehat{w\otimes w}(k)n|^2 .
$$
The Fourier normalization is Parseval for spatial averages. The product must be formed without aliasing. In a truncated simulation one can further restrict the sum for the upper bound to modes retained in the base velocity.

Let $\epsilon=\nu\overline{\|\nabla u\|_2^2}>0$, $\tau_\eta=(\nu/\epsilon)^{1/2}$, $\eta=(\nu^3/\epsilon)^{1/4}$ and $\lambda_T=T^{-1}\log(\|v(T)\|_2/\|v(0)\|_2)$ on the same interval of length $T$. Then
$$
\boxed{\lambda_T\tau_\eta+\eta^2\overline G-\tau_\eta\overline b
\ \le\ \sqrt{\overline B}\ \le\ \sqrt{\overline I/3}.}
$$
Indeed, the linearized momentum equation paired with $w$ gives
$$
\frac{d}{dt}\log\|v\|_2
=-\langle S(u):Q\rangle-\nu G+b .
$$
The pressure and advective transport integrate to zero. Replacing $Q$ by $\Pi Q$ in the production term does not change it. Cauchy–Schwarz over space and time gives the first inequality with the stated normalization. For a fixed $w$ the production supremum over solenoidal $u$ with $\|\nabla u\|_2=1$ is exactly $\sqrt B$, achieved in $H^1$ by taking the strain opposite to $\Pi Q$ when nonzero.

For example a constant-power driving law $F=P u_L/\|u_L\|_2^2$, $u_L$ the projection onto a fixed low shell, with prescribed $P>0$ and nonzero $u_L$, contributes
$$
 b=P\left(\frac{\|w_L\|_2^2}{\|u_L\|_2^2}
 -2\frac{\langle w_L\cdot u_L\rangle^2}{\|u_L\|_2^4}\right).
$$
Using no tangent forcing for this law would in general target a different exponent.

Take the long-time limit along a leading tangent when the required averages and exponent exist. With prescribed forcing, $\lambda_1\tau_\eta>1$ requires
$$
\overline I>3(1+\eta^2\overline G)^2+
\tfrac32\overline{\|(1-\Pi)Q\|_2^2}.
$$
With feedback, subtract $\tau_\eta\overline b$ inside the square if the resulting parenthesis is positive. If $\lambda_1\tau_\eta\sim c\,Re_\lambda^\alpha$ with $c,\alpha>0$ and $\tau_\eta\overline b=o(Re_\lambda^\alpha)$, then
$$
\liminf_{Re_\lambda\to\infty}
\overline B/Re_\lambda^{2\alpha}\ge c^2,\qquad
\liminf_{Re_\lambda\to\infty}
\overline I/Re_\lambda^{2\alpha}\ge 3c^2.
$$
In particular a one-third power for this norm exponent would require at least two-thirds-power growth of the averaged fourth moment. These conclusions concern the time average of the logarithmic rate, not a logarithm taken after ensemble averaging the perturbation energy.

## Is the coefficient improvable by incompressibility alone?

For every finite $I_*\ge1$ there exist smooth, periodic, zero-mean, divergence-free $u_j,w_j$ with $\|\nabla u_j\|_2=\|w_j\|_2=1$, for which
$$
 I(w_j)\longrightarrow I_*,\qquad
 -\langle S(u_j):Q(w_j)\rangle\longrightarrow\sqrt{I_*/3}.
$$
In particular this statement allows arbitrarily large prescribed limiting fourth moments. It rules out improving the factor $1/\sqrt3$ by just exploiting compatibility of the strain and solenoidality of the perturbation. Damping and dynamical coevolution can still lower actual rates.

Here is a constructive proof on the unit torus. First build a tensor field taking values
$$
 0,\qquad p^{-1}Q_i,\quad Q_i=e_i\otimes e_i-\mathsf1/3,\quad i=1,2,3,
 \qquad p=1/I_*.
$$
Use the nonzero values on a fixed region of volume $p$, for example a slab with indicator $H$. We will make its component outside the strain subspace arbitrarily small in $L^2$.

We use one elementary oscillation fact. For a fixed scalar mask $a\in L^2$, bounded one-periodic zero-mean profile $f$, nonzero integer direction $d$ and constant symmetric matrix $M$ compatible at $d$ (that is, $\Pi_d M=M$),
$$
\|(1-\Pi)[a(x) f(Nd\cdot x) M]\|_2\to0
$$
as integers $N\to\infty$. Approximate $a$ by a trigonometric polynomial in $L^2$, with uniform error control in the product by boundedness of $f$. For a single mode of the mask, the nonzero harmonics of $f$ shift to frequencies $k+lNd$ with $l\ne0$. Their projection errors tend to zero by continuity of the direction projector at $\pm d$, and Parseval and dominated convergence finish the proof.

Put $D_{ij}=Q_i-Q_j$. This is compatible at $d_{ij}=e_i+e_j$ since
$$
 D_{ij}=\tfrac12[d_{ij}\otimes(e_i-e_j)+(e_i-e_j)\otimes d_{ij}].
$$
Let $F$ alternate between $+1$ and $-1$ over equal half periods and let $g$ be the indicator of the first third of each period. At the coarse level use $A=D_{23}/3$ or $-A$ according to $F(Nd_{23}\cdot x)$. Multiplication by $H/p$ leaves only a vanishing incompatible part as $N$ grows. Write $H_+,H_-$ for the parts of $H$ with the two respective signs. The key identities are
$$
 A=Q_1/3+2Q_2/3,\qquad -A=Q_1/3+2Q_3/3.
$$
At fixed $N$ add to the coarse tensor
$$
 \frac{H_+}p [g(Md_{12}\cdot x)-1/3]D_{12}
 +\frac{H_-}p [g(Md_{13}\cdot x)-1/3]D_{13}.
$$
For large integer $M$ the oscillation fact applies to each addition. The resulting tensor $Q^*$ now takes exactly the desired values. First choosing $N$ and then $M$ makes the incompatible part as small as desired.

It remains to realize these choices approximately by **solenoidal vectors**, since tensor compatibility alone does not give the claim. Hold the two frequencies fixed and let $H_i$ denote the indicators where $Q^*=p^{-1}Q_i$. Pick integer unit directions $r_i$ perpendicular to $e_i$, set $a_i=e_i\times r_i$, and choose a bounded periodic Lipschitz primitive $G_0$ of $F$. The field
$$
 w^*=p^{-1/2}\sum_i H_i(x) F(Kr_i\cdot x)e_i
$$
has $Q(w^*)=Q^*$, second moment 1 and fourth moment $1/p$ for every positive integer $K$. To enforce zero divergence, replace the $H_i$ by smooth approximations $h_i$ in $L^4$ and use
$$
 w=p^{-1/2}\sum_i\nabla\times\left[ K^{-1}a_i h_i(x)G_0(Kr_i\cdot x)\right].
$$
This periodic curl has zero mean. Terms differentiating the primitive give the desired signed directions because $r_i\times a_i=e_i$. The remaining terms are $O(1/K)$ in $L^4$ for fixed smooth masks. Thus one can approximate $w^*$ in $L^4$ to arbitrary accuracy by first fixing good masks, then taking $K$ large, and finally smoothing the curl by periodic mollification. The reference $w^*$ may vary with $K$, but its stress and moments do not. Normalization to unit $L^2$ norm preserves the approximations. Since $Q$ is continuous from $L^4$ to $L^2$, choose a diagonal sequence to get $B(w_j)\to I_*/3$. For each smooth $w_j$ the optimizing strain above corresponds to a smooth zero-mean velocity by its Fourier representation. This proves the sharpness assertion.

The construction introduces arbitrarily fine gradients. It is not a family of stationary turbulent solutions, and the threshold above is necessary only. Deciding the actual exponent or whether the threshold is crossed requires input on the distribution and evolution of leading tangents.
