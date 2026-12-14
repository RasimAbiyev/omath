---
title: "Türev I - tanım ve üs kuralı"
exercises:
  - q: "x^5 ifadesinin x'e göre türevini alın."
    a: "5*x^4"
    hint: "Üs kuralı: üssü başa indirin ve üsten 1 çıkarın."
    solution: "d/dx x^5 = 5 x^4."
  - q: "3x^2 + 4x - 7 ifadesinin türevini alın."
    a: "6*x + 4"
    hint: "Her terimin ayrı ayrı türevini alın. Sabit sayının türevi 0'dır."
    solution: "6x + 4 - 0."
  - q: "f(x) = x^3 fonksiyonunun x = 2 noktasındaki eğimi nedir? (sayısal değer)"
    kind: number
    a: "12"
    hint: "Önce f'(x) türevini bulun, ardından x = 2 yazın."
    solution: "f'(x) = 3x^2 olduğundan f'(2) = 12 bulunur."
---
# Türev I

## Temel fikir: tek bir noktadaki eğim
Bir doğrunun eğimi dikey değişim / yatay değişimdir. Bir eğride ise eğim noktadan noktaya değişir. **Türev** `f'(x)`, eğrinin `x` noktasındaki eğimidir.

## Tanım
f'(x) = lim_{h -> 0}  ( f(x + h) - f(x) ) / h
Birbirine yakın iki nokta alın, bu iki noktadan geçen doğrunun eğimini hesaplayın ve ardından noktaların birleşmesini (aradaki mesafenin sıfıra yaklaşmasını) sağlayın.

## Kurallar (tümü tanımdan elde edilir)
| Kural | Formül |
|---|---|
| Sabit | `d/dx c = 0` |
| Üs | `d/dx x^n = n * x^(n-1)` |
| Sabit çarpan | `d/dx (c*f) = c * f'` |
| Toplam | `d/dx (f + g) = f' + g'` |

## Örnek
`d/dx (4x^3 - 2x) = 12x^2 - 2`

İpucu: Her kuralın adım adım uygulanışını görmek için `omath derive "4x^3 - 2x"` komutunu kullanabilirsiniz.
