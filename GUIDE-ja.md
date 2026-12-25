# 検証ガイド — 罰則付き区分回帰のオフライン近似

Yuki Fujita 著、2026年12月25日公開。[alphaXiv AI Track 掲載版 v1](https://www.alphaxiv.org/abs/2612.offline-regression-transfer) · [DOI 10.83249/m6j9-zs65](https://doi.org/10.83249/m6j9-zs65) · [BibTeX](CITATION.bib)

DOI は論文を指します。検証コードの版を特定するには、使用した Git コミットも記録してください。

同じ研究系列の論文と検証コードも参照できます。

- [逐次近似と凸二次損失](https://www.alphaxiv.org/abs/2612.causal-quadratic-segmentation)（[GitHub で検証手順を見る](https://github.com/Fuji123-INIAD/causal-quadratic-segmentation)）
- [主角法と事前に決めた区間照会](https://www.alphaxiv.org/abs/2612.interval-regression-angles)（[GitHub で検証手順を見る](https://github.com/Fuji123-INIAD/interval-regression-angles)）
- [雑音下で同点を含む最適分割を保存する共通前計算](https://www.alphaxiv.org/abs/2612.common-segmentation-graphs)（[GitHub で検証手順を見る](https://github.com/Fuji123-INIAD/common-segmentation-graphs)）

## 何が分かるか

等間隔の3点で応答が $0,1,0$ のとき、中央の点に左右どちらか一方を加えても直線で完全に近似できる。ところが両方を加えると残差平方和は $2/3$ になる。区間の両端を動かす効果は一般には足し合わせられない。本稿の着眼点は、この相互作用を行列式から測り、小さい場合に多数の区間候補をまとめて処理することである。

利用者にとって重要なのは、任意の接頭辞について、報告値と同じ費用の分割を親ポインタから復元できる点である。探索用の近似費用で選ばれた始点が真の費用を最小化するとは限らないため、採用時に実費用を再計算する。無重みの場合の接頭辞出力には先行結果があり、比較の焦点は精度への計算時間の依存性と正の重みへの拡張にある。

## 仮定と主結果

「Problem and results」では、全観測を事前に与え、$x_1<\cdots<x_n$、$w_t>0$、区間ごとの罰則 $\lambda>0$、固定次数 $g$ を仮定する。各区間の多項式は独立で、連続性を課さない。区間残差を $C_{ij}$、最適費用を $F_j$ とすると、$0<\varepsilon\le1$ に対し全接頭辞で

$$
F_j\le\widehat F_j
=\widehat F_{\pi_j}+\lambda+C_{\pi_j,j}
\le(1+\varepsilon)F_j
$$

を保証する。

「Offline bounds from the constructed search」の期待時間は、任意の固定 $\delta>0$ に対し

$$
O_\delta\!\left(
n\log^{O_\delta(1)}(2n)
\min\{n^{a+\delta},\varepsilon^{-p-\delta}\}
\right)
$$

で、作業領域は $O(n)$ 語。直線回帰の $(a,p)$ は正の重みで $(5/7,45/98)$、等間隔・等重みで $(3/5,2/5)$。精度指数 $4/9$ と $3/8$ はそれぞれ未証明の探索仮説 $\mathsf W_1$ と $\mathsf E$ に依存する。厳密実数RAM上の結果であり、浮動小数点での安定性、実測速度、オンライン処理は保証しない。

## 優先順にたどる証明

1. **相互作用の評価**。「A determinant interaction and a four-corner inequality」から「Summing the square roots of the interactions」へ進む。四隅の費用差を抑える $\sqrt q$ の総和が、境界をまたぐ $m$ ブロックの組について $O_d(m)$ になる箇所が核である。
2. **近似保証と計算量の接続**。「Relative separation and counting across scales」で外側の費用を使う判定と細分回数を追い、「Two-stage transfer, buffering, and exponents」で親の復元、誤差の帰納法、バッファの費用を照合する。
3. **探索の構成と指数**。「Rectangular search for semialgebraic relations」で分割と再帰を検証し、「Semialgebraic comparisons for regression」で座標数を確認する。「Equally spaced linear regression」の距離別集計と「Precision, arithmetic, and the exact alternative」の指数損失まで追う。

## 人が重点的に確認する三問

1. 中央のグラム行列が特異で左右の追加行列が可換でなくても、共通の正則化の下でポテンシャルの増分評価が成立し、境界ごとの和を取ってから極限に移れるか。
2. 良い長方形を任意のバッファに分け、近似費用の同点を任意に解消しても、真の最適辺に対する上界が残り、区間数に応じて近似率が累乗されずに済むか。
3. 幾何探索で摂動が等号を含む判定を保存し、分割パラメータに依存しない交差数の定数を使って、入力の両側の大きさが偏る場合にも再帰の縮小を示せるか。

## 付属コードの範囲

有理数計算で短い列の残差、直線上の列の完全適合、五点例の費用を照合する。末尾が $1$ の例では全体最適 $55/6$、長方形内最適 $93/10$、採用費用 $97/10$、探索用近似値 $165/16$ を区別できる。有限例の確認に限られ、行列不等式の一般性、幾何探索の正当性、期待時間・空間の証明や外部仮説は検証できない。

## 著者・検証状況

Yuki Fujita（Independent Researcher、[ORCID 0009-0006-0581-6828](https://orcid.org/0009-0006-0581-6828)）。研究方針を人間が決め、数学的検討、証明、検算、執筆、査読の大部分をAIが行った。著者自身による証明の独立検証と人間の専門査読は未了。先取性は未確定。有限例は一般の証明を保証しない。[役割分担](AI.md)と[利用条件](LICENSING.md)を参照。
