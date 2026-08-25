# Forks of jonnyhyman/Chaos

Inventory of the fork network of <https://github.com/jonnyhyman/Chaos>, captured **2026-08-25** from the GitHub REST API.

The point of this list is one question: has anyone already done work worth pulling in -- a Python 3.x fix, a dependency bump, a bug fix? The short answer is no. Details below.

## At a glance

| | |
|---|---|
| Forks listed by the API | **310** |
| `forks_count` reported on the parent | 307 |
| Forks with at least one star | 14 |
| Archived forks | 1 |
| Forks that have themselves been forked | 0 |
| Forks that pushed something after forking | 39 |
| Of those, checked against upstream | 12 |
| Of those, actually ahead of upstream | **4** |

The API returns 310 entries while the parent reports `forks_count: 307`. GitHub's counter and the listing are maintained separately and drift; the 310 listed here are all distinct repositories.

Forks created per year: **2020** 180, **2021** 59, **2022** 35, **2023** 19, **2024** 5, **2025** 7, **2026** 5 -- 180 of 310 were made in the year the Veritasium video came out.

## The only forks that are ahead of upstream

Twelve forks pushed something after forking *and* did so in 2024 or later; those were compared against `jonnyhyman/Chaos@master` commit by commit. Four carry their own commits, and not one of them touches the project itself:

| Fork | Ahead | Behind | What is in it |
|---|---|---|---|
| [Fernando-Rodrigo/Chaos](https://github.com/Fernando-Rodrigo/Chaos) | 3 | 0 | 3 commits titled `Update` plus an upstream merge. The compare view reports **8,756 changed files** -- unrelated material dumped into the fork, not a change to Chaos. |
| [forky-mcforkface/Chaos](https://github.com/forky-mcforkface/Chaos) | 3 | 10 | Adds Semgrep CI config. Tooling, no code change. |
| [SNCECKIE/Chaos](https://github.com/SNCECKIE/Chaos) | 1 | 0 | `Delete .DS_Store`. That is the whole diff. |
| [sethupavan12/Chaos](https://github.com/sethupavan12/Chaos) | 1 | 10 | `Created using Colab` -- adds `nb/Qwen2.5_(3B)-GRPO.ipynb`, an unrelated LLM notebook. The repo is being used as scratch space. |

The other eight of the twelve are `identical` to or purely `behind` upstream: `AlanHowlett/Chaos`, `AllocatedSpace/Chaos`, `gkalia7/Chaos`, `is-this-echo/Chaos`, `kobros-tech/Chaos`, `lili2311/Chaos`, `rahul-as-dev/Logistic-Curves`, `ramrahul45/Chaos`.

### None of them fixed the dependencies

`requirements.txt` was fetched raw from all four diverged forks. All four still carry the original pins; two carry an even older, fully pinned version (`numpy==1.18.1`, `numba==0.48.0`, ...) that predates the upstream loosening. The Python 3.12 work in this repository has no prior art in the fork network.

## Forks that pushed after forking

A fork's `pushed_at` is inherited from the parent at fork time and only moves when its owner pushes, so `pushed_at > created_at` flags likely own commits. It is a heuristic, not proof -- the twelve most recent were verified properly above, the rest below were not. Being on this list does not mean a fork actually diverged.

| Fork | Created | Last push | Verified |
|---|---|---|---|
| [Fernando-Rodrigo/Chaos](https://github.com/Fernando-Rodrigo/Chaos) | 2021-02-26 | 2026-05-28 | **ahead by 3** |
| [ramrahul45/Chaos](https://github.com/ramrahul45/Chaos) | 2020-01-30 | 2026-03-01 | identical |
| [lili2311/Chaos](https://github.com/lili2311/Chaos) | 2020-02-03 | 2026-02-10 | behind |
| [SNCECKIE/Chaos](https://github.com/SNCECKIE/Chaos) | 2025-12-10 | 2025-12-10 | **ahead by 1** |
| [sethupavan12/Chaos](https://github.com/sethupavan12/Chaos) | 2020-10-18 | 2025-02-19 | **ahead by 1** |
| [kobros-tech/Chaos](https://github.com/kobros-tech/Chaos) | 2022-12-11 | 2025-01-04 | identical |
| [is-this-echo/Chaos](https://github.com/is-this-echo/Chaos) | 2022-02-18 | 2024-12-13 | identical |
| [AlanHowlett/Chaos](https://github.com/AlanHowlett/Chaos) | 2023-09-06 | 2024-07-31 | identical |
| [rahul-as-dev/Logistic-Curves](https://github.com/rahul-as-dev/Logistic-Curves) | 2022-04-17 | 2024-07-21 | identical |
| [forky-mcforkface/Chaos](https://github.com/forky-mcforkface/Chaos) | 2022-09-07 | 2024-05-14 | **ahead by 3** |
| [gkalia7/Chaos](https://github.com/gkalia7/Chaos) | 2021-03-07 | 2024-05-13 | identical |
| [AllocatedSpace/Chaos](https://github.com/AllocatedSpace/Chaos) | 2023-04-10 | 2024-04-19 | identical |
| [Uncodedtech/Chaos](https://github.com/Uncodedtech/Chaos) | 2021-02-28 | 2023-10-17 | not checked |
| [vsrjav/Chaos](https://github.com/vsrjav/Chaos) | 2021-02-28 | 2023-10-17 | not checked |
| [hellohigeark/Chaos](https://github.com/hellohigeark/Chaos) | 2023-05-16 | 2023-05-16 | not checked |
| [ali-zubair/Chaos](https://github.com/ali-zubair/Chaos) | 2023-01-23 | 2023-01-23 | not checked |
| [Kallenhard1/Chaos](https://github.com/Kallenhard1/Chaos) | 2021-05-12 | 2023-01-06 | not checked |
| [sgparry/Chaos](https://github.com/sgparry/Chaos) | 2022-11-26 | 2022-11-26 | not checked |
| [JoeSangiolo/Chaos](https://github.com/JoeSangiolo/Chaos) | 2022-11-19 | 2022-11-19 | not checked |
| [informaticacba/Chaos](https://github.com/informaticacba/Chaos) | 2021-10-11 | 2022-06-22 | not checked |
| [voidp34r/Chaos](https://github.com/voidp34r/Chaos) | 2020-07-14 | 2022-06-22 | not checked |
| [prince206/Chaos](https://github.com/prince206/Chaos) | 2020-09-12 | 2022-04-28 | not checked |
| [NicolasDevel/Chaos](https://github.com/NicolasDevel/Chaos) | 2022-03-19 | 2022-03-19 | not checked |
| [tiagovla/Chaos](https://github.com/tiagovla/Chaos) | 2021-12-07 | 2021-12-13 | not checked |
| [pierfra-rocci/Chaos](https://github.com/pierfra-rocci/Chaos) | 2020-02-17 | 2021-11-15 | not checked |
| [hdquemada/Chaos](https://github.com/hdquemada/Chaos) | 2020-01-31 | 2021-08-24 | not checked |
| [Ammar-motoin/Chaos](https://github.com/Ammar-motoin/Chaos) | 2021-04-08 | 2021-04-08 | not checked |
| [Atrejoe/Chaos](https://github.com/Atrejoe/Chaos) | 2021-01-18 | 2021-01-18 | not checked |
| [mtulow/Chaos](https://github.com/mtulow/Chaos) | 2020-09-29 | 2020-10-28 | not checked |
| [AaronRGP/Chaos](https://github.com/AaronRGP/Chaos) | 2020-10-01 | 2020-10-01 | not checked |
| [a1ip/Chaos](https://github.com/a1ip/Chaos) | 2020-08-19 | 2020-09-24 | not checked |
| [StephenGenusa/Chaos](https://github.com/StephenGenusa/Chaos) | 2020-08-28 | 2020-08-29 | not checked |
| [daviz00/Chaos](https://github.com/daviz00/Chaos) | 2020-08-23 | 2020-08-23 | not checked |
| [mehrdad-shokri/Chaos](https://github.com/mehrdad-shokri/Chaos) | 2020-02-03 | 2020-08-19 | not checked |
| [suhaibmujahid/Chaos](https://github.com/suhaibmujahid/Chaos) | 2020-03-11 | 2020-08-14 | not checked |
| [nickzherdev/Chaos](https://github.com/nickzherdev/Chaos) | 2020-02-14 | 2020-03-08 | not checked |
| [billchenxi/Chaos](https://github.com/billchenxi/Chaos) | 2020-02-09 | 2020-02-09 | not checked |
| [nablabits/Chaos](https://github.com/nablabits/Chaos) | 2020-01-31 | 2020-02-01 | not checked |
| [Abhi011999/Chaos](https://github.com/Abhi011999/Chaos) | 2020-01-31 | 2020-01-31 | not checked |

## All forks

All 310 entries, newest fork first. Zero stars plus a last push equal to the upstream's 2023-10-17 means an untouched copy.

| # | Fork | Created | Last push | Stars |
|---|---|---|---|---|
| 1 | [somera/Chaos](https://github.com/somera/Chaos) | 2026-08-25 | 2023-10-17 |  |
| 2 | [NITRR-Vivek/Chaos](https://github.com/NITRR-Vivek/Chaos) | 2026-08-17 | 2023-10-17 |  |
| 3 | [shinseunge0n/Chaos](https://github.com/shinseunge0n/Chaos) | 2026-07-22 | 2023-10-17 |  |
| 4 | [blackboxprogramming/Chaos](https://github.com/blackboxprogramming/Chaos) | 2026-04-08 | 2023-10-17 |  |
| 5 | [Abdullah-js/Chaos](https://github.com/Abdullah-js/Chaos) | 2026-04-02 | 2023-10-17 |  |
| 6 | [SNCECKIE/Chaos](https://github.com/SNCECKIE/Chaos) | 2025-12-10 | 2025-12-10 |  |
| 7 | [SirBak3r/Chaos](https://github.com/SirBak3r/Chaos) | 2025-10-27 | 2023-10-17 |  |
| 8 | [hx404x/Chaos](https://github.com/hx404x/Chaos) | 2025-08-01 | 2023-10-17 |  |
| 9 | [PataMali/Chaos](https://github.com/PataMali/Chaos) | 2025-07-11 | 2023-10-17 |  |
| 10 | [danysan2000/Chaos](https://github.com/danysan2000/Chaos) | 2025-07-02 | 2023-10-17 |  |
| 11 | [anacarolRicciardi/Chaos](https://github.com/anacarolRicciardi/Chaos) | 2025-04-30 | 2023-10-17 |  |
| 12 | [gonzalezulises/Chaos](https://github.com/gonzalezulises/Chaos) *(archived)* | 2025-04-29 | 2023-10-17 |  |
| 13 | [ichit/Chaos](https://github.com/ichit/Chaos) | 2024-12-04 | 2023-10-17 |  |
| 14 | [hvandam2/Chaos](https://github.com/hvandam2/Chaos) | 2024-11-07 | 2023-10-17 |  |
| 15 | [nicolas-oliveira/Chaos](https://github.com/nicolas-oliveira/Chaos) | 2024-10-01 | 2023-10-17 |  |
| 16 | [glore/Chaos_Mandelbrot](https://github.com/glore/Chaos_Mandelbrot) | 2024-07-15 | 2023-10-17 |  |
| 17 | [MathewosEnd/Chaos](https://github.com/MathewosEnd/Chaos) | 2024-02-15 | 2023-10-17 |  |
| 18 | [JasmineRuixiang/Chaos_Logistic](https://github.com/JasmineRuixiang/Chaos_Logistic) | 2023-12-10 | 2023-10-17 |  |
| 19 | [hrishikeshkhade/Chaos](https://github.com/hrishikeshkhade/Chaos) | 2023-11-16 | 2023-10-17 |  |
| 20 | [justcherie/Chaos](https://github.com/justcherie/Chaos) | 2023-10-14 | 2023-02-08 |  |
| 21 | [Hela777/Chaos](https://github.com/Hela777/Chaos) | 2023-10-11 | 2023-02-08 |  |
| 22 | [proteanmetamorphoses/Chaos](https://github.com/proteanmetamorphoses/Chaos) | 2023-10-07 | 2023-02-08 |  |
| 23 | [dishakamale/Chaos](https://github.com/dishakamale/Chaos) | 2023-09-29 | 2023-02-08 |  |
| 24 | [uncrayon/Chaos](https://github.com/uncrayon/Chaos) | 2023-09-23 | 2023-02-08 |  |
| 25 | [hiatusss/Chaos](https://github.com/hiatusss/Chaos) | 2023-09-15 | 2023-02-08 |  |
| 26 | [AlanHowlett/Chaos](https://github.com/AlanHowlett/Chaos) | 2023-09-06 | 2024-07-31 |  |
| 27 | [sripillutla/Chaos](https://github.com/sripillutla/Chaos) | 2023-08-29 | 2023-02-08 |  |
| 28 | [MufanColin/Chaos](https://github.com/MufanColin/Chaos) | 2023-08-18 | 2023-02-08 |  |
| 29 | [karenda/Chaos](https://github.com/karenda/Chaos) | 2023-07-24 | 2023-02-08 | 1 |
| 30 | [omgupta1608/chaos](https://github.com/omgupta1608/chaos) | 2023-05-30 | 2023-02-08 | 1 |
| 31 | [hellohigeark/Chaos](https://github.com/hellohigeark/Chaos) | 2023-05-16 | 2023-05-16 |  |
| 32 | [AllocatedSpace/Chaos](https://github.com/AllocatedSpace/Chaos) | 2023-04-10 | 2024-04-19 |  |
| 33 | [agungnawan/ChaosLogisticMap](https://github.com/agungnawan/ChaosLogisticMap) | 2023-03-07 | 2023-02-08 |  |
| 34 | [atdan/Chaos-Fractals](https://github.com/atdan/Chaos-Fractals) | 2023-02-05 | 2022-06-22 |  |
| 35 | [dhanvi6/Chaos](https://github.com/dhanvi6/Chaos) | 2023-02-04 | 2022-06-22 |  |
| 36 | [ali-zubair/Chaos](https://github.com/ali-zubair/Chaos) | 2023-01-23 | 2023-01-23 |  |
| 37 | [kobros-tech/Chaos](https://github.com/kobros-tech/Chaos) | 2022-12-11 | 2025-01-04 |  |
| 38 | [sgparry/Chaos](https://github.com/sgparry/Chaos) | 2022-11-26 | 2022-11-26 |  |
| 39 | [JoeSangiolo/Chaos](https://github.com/JoeSangiolo/Chaos) | 2022-11-19 | 2022-11-19 |  |
| 40 | [aeroue/Chaos](https://github.com/aeroue/Chaos) | 2022-11-19 | 2022-06-22 |  |
| 41 | [Vetraxzone/Chaos](https://github.com/Vetraxzone/Chaos) | 2022-10-21 | 2022-06-22 |  |
| 42 | [nondayo/Chaos](https://github.com/nondayo/Chaos) | 2022-10-11 | 2022-06-22 | 1 |
| 43 | [ya-sh-vardh-an/Chaos_graph](https://github.com/ya-sh-vardh-an/Chaos_graph) | 2022-09-11 | 2022-06-22 |  |
| 44 | [forky-mcforkface/Chaos](https://github.com/forky-mcforkface/Chaos) | 2022-09-07 | 2024-05-14 |  |
| 45 | [shizacat/Chaos](https://github.com/shizacat/Chaos) | 2022-09-02 | 2022-06-22 |  |
| 46 | [JoseRFJuniorLLMs/Chaos](https://github.com/JoseRFJuniorLLMs/Chaos) | 2022-08-31 | 2022-06-22 |  |
| 47 | [johnypark/Chaos_vis_Mandelbrot_set](https://github.com/johnypark/Chaos_vis_Mandelbrot_set) | 2022-08-15 | 2022-06-22 |  |
| 48 | [Vedanth-18/Chaos](https://github.com/Vedanth-18/Chaos) | 2022-07-19 | 2022-06-22 |  |
| 49 | [GradMono/Chaos](https://github.com/GradMono/Chaos) | 2022-07-17 | 2022-06-22 |  |
| 50 | [Minseo0717/Chaos](https://github.com/Minseo0717/Chaos) | 2022-07-12 | 2022-06-22 |  |
| 51 | [DeysZam/Chaos](https://github.com/DeysZam/Chaos) | 2022-07-05 | 2022-06-22 |  |
| 52 | [knightpalace/Chaos](https://github.com/knightpalace/Chaos) | 2022-06-07 | 2022-03-19 |  |
| 53 | [Mark42/Chaos](https://github.com/Mark42/Chaos) | 2022-05-24 | 2022-03-19 |  |
| 54 | [Shixi99/Chaos](https://github.com/Shixi99/Chaos) | 2022-05-09 | 2022-03-19 |  |
| 55 | [martin3lli/Chaos](https://github.com/martin3lli/Chaos) | 2022-05-06 | 2022-03-19 |  |
| 56 | [antomoreno21/Chaos](https://github.com/antomoreno21/Chaos) | 2022-04-25 | 2022-03-19 |  |
| 57 | [rahul-as-dev/Logistic-Curves](https://github.com/rahul-as-dev/Logistic-Curves) | 2022-04-17 | 2024-07-21 |  |
| 58 | [BunnyNomics101/Chaos](https://github.com/BunnyNomics101/Chaos) | 2022-04-03 | 2022-03-19 |  |
| 59 | [catsynth/Chaos](https://github.com/catsynth/Chaos) | 2022-04-01 | 2022-03-19 |  |
| 60 | [shivamkgw/Chaos](https://github.com/shivamkgw/Chaos) | 2022-03-23 | 2022-03-19 |  |
| 61 | [cr2551/Chaos](https://github.com/cr2551/Chaos) | 2022-03-21 | 2022-03-19 |  |
| 62 | [NicolasDevel/Chaos](https://github.com/NicolasDevel/Chaos) | 2022-03-19 | 2022-03-19 |  |
| 63 | [1428900707/Chaos](https://github.com/1428900707/Chaos) | 2022-03-03 | 2021-01-18 |  |
| 64 | [solomonvimal/Chaos](https://github.com/solomonvimal/Chaos) | 2022-02-27 | 2021-01-18 |  |
| 65 | [mekonnenassefa/Chaos](https://github.com/mekonnenassefa/Chaos) | 2022-02-20 | 2021-01-18 |  |
| 66 | [is-this-echo/Chaos](https://github.com/is-this-echo/Chaos) | 2022-02-18 | 2024-12-13 |  |
| 67 | [Clopas/Chaos](https://github.com/Clopas/Chaos) | 2022-02-05 | 2021-01-18 |  |
| 68 | [morey-ow/Chaos](https://github.com/morey-ow/Chaos) | 2022-01-26 | 2021-01-18 |  |
| 69 | [ParadoxDev137/Chaos](https://github.com/ParadoxDev137/Chaos) | 2022-01-24 | 2021-01-18 |  |
| 70 | [311-555-2368/Chaos](https://github.com/311-555-2368/Chaos) | 2022-01-08 | 2021-01-18 |  |
| 71 | [sffej/Chaos](https://github.com/sffej/Chaos) | 2022-01-07 | 2021-01-18 | 1 |
| 72 | [whiskey-2/Chaos](https://github.com/whiskey-2/Chaos) | 2021-12-30 | 2021-01-18 |  |
| 73 | [aagrandaz/Chaos](https://github.com/aagrandaz/Chaos) | 2021-12-28 | 2021-01-18 |  |
| 74 | [tiagovla/Chaos](https://github.com/tiagovla/Chaos) | 2021-12-07 | 2021-12-13 |  |
| 75 | [juanmasev/Chaos](https://github.com/juanmasev/Chaos) | 2021-12-02 | 2021-01-18 |  |
| 76 | [karthikeya04/Chaos](https://github.com/karthikeya04/Chaos) | 2021-11-19 | 2021-01-18 |  |
| 77 | [aparupbehera/Chaos](https://github.com/aparupbehera/Chaos) | 2021-11-14 | 2021-01-18 |  |
| 78 | [arthur104/Chaos](https://github.com/arthur104/Chaos) | 2021-10-12 | 2021-01-18 |  |
| 79 | [informaticacba/Chaos](https://github.com/informaticacba/Chaos) | 2021-10-11 | 2022-06-22 | 1 |
| 80 | [ActualAero/Chaos](https://github.com/ActualAero/Chaos) | 2021-09-23 | 2021-01-18 |  |
| 81 | [EmmanuelLee26/Chaos](https://github.com/EmmanuelLee26/Chaos) | 2021-09-09 | 2021-01-18 |  |
| 82 | [gaofei/Chaos](https://github.com/gaofei/Chaos) | 2021-09-06 | 2021-01-18 |  |
| 83 | [Khamar-Uz-Zama/Chaos](https://github.com/Khamar-Uz-Zama/Chaos) | 2021-08-29 | 2021-01-18 |  |
| 84 | [andrewolal/Chaos](https://github.com/andrewolal/Chaos) | 2021-08-16 | 2021-01-18 |  |
| 85 | [generic-user/Chaos](https://github.com/generic-user/Chaos) | 2021-08-05 | 2021-01-18 |  |
| 86 | [hung-yu-Chou/Chaos](https://github.com/hung-yu-Chou/Chaos) | 2021-08-04 | 2021-01-18 |  |
| 87 | [tungthit/Chaos](https://github.com/tungthit/Chaos) | 2021-08-01 | 2021-01-18 |  |
| 88 | [MarcGodard/Chaos](https://github.com/MarcGodard/Chaos) | 2021-07-08 | 2021-01-18 |  |
| 89 | [Mist41/Chaos](https://github.com/Mist41/Chaos) | 2021-07-06 | 2021-01-18 |  |
| 90 | [allissonrey/Chaos](https://github.com/allissonrey/Chaos) | 2021-06-26 | 2021-01-18 |  |
| 91 | [Mangia17/Chaos](https://github.com/Mangia17/Chaos) | 2021-06-23 | 2021-01-18 |  |
| 92 | [navyz/Chaos](https://github.com/navyz/Chaos) | 2021-06-21 | 2021-01-18 |  |
| 93 | [aneeshd/Chaos](https://github.com/aneeshd/Chaos) | 2021-06-16 | 2021-01-18 |  |
| 94 | [kartiks-21/Chaos](https://github.com/kartiks-21/Chaos) | 2021-06-13 | 2021-01-18 |  |
| 95 | [anilbhusal/Chaos](https://github.com/anilbhusal/Chaos) | 2021-06-10 | 2021-01-18 | 1 |
| 96 | [brunojuca/Chaos](https://github.com/brunojuca/Chaos) | 2021-06-07 | 2021-01-18 |  |
| 97 | [randalthor17/Chaos](https://github.com/randalthor17/Chaos) | 2021-06-07 | 2021-01-18 |  |
| 98 | [Jhoanbitcoin/Chaos](https://github.com/Jhoanbitcoin/Chaos) | 2021-06-03 | 2021-01-18 |  |
| 99 | [Betancourt1/Chaos](https://github.com/Betancourt1/Chaos) | 2021-06-03 | 2021-01-18 | 1 |
| 100 | [eiden0/Chaos](https://github.com/eiden0/Chaos) | 2021-06-01 | 2021-01-18 |  |
| 101 | [PaliwalUmesh/Chaos](https://github.com/PaliwalUmesh/Chaos) | 2021-05-23 | 2021-01-18 | 1 |
| 102 | [Kallenhard1/Chaos](https://github.com/Kallenhard1/Chaos) | 2021-05-12 | 2023-01-06 |  |
| 103 | [bbpatil/Chaos](https://github.com/bbpatil/Chaos) | 2021-05-02 | 2021-01-18 |  |
| 104 | [33Ozzyyy/Chaos](https://github.com/33Ozzyyy/Chaos) | 2021-04-28 | 2021-01-18 |  |
| 105 | [vpt101/Chaos](https://github.com/vpt101/Chaos) | 2021-04-23 | 2021-01-18 |  |
| 106 | [mariocastro73/Chaos](https://github.com/mariocastro73/Chaos) | 2021-04-16 | 2021-01-18 |  |
| 107 | [Ammar-motoin/Chaos](https://github.com/Ammar-motoin/Chaos) | 2021-04-08 | 2021-04-08 | 1 |
| 108 | [mohittaneja7/Chaos](https://github.com/mohittaneja7/Chaos) | 2021-04-05 | 2021-01-18 |  |
| 109 | [Denisnjeru/Chaos](https://github.com/Denisnjeru/Chaos) | 2021-03-28 | 2021-01-18 |  |
| 110 | [joel697/Chaos](https://github.com/joel697/Chaos) | 2021-03-18 | 2021-01-18 |  |
| 111 | [gwierink/Chaos](https://github.com/gwierink/Chaos) | 2021-03-18 | 2021-01-18 |  |
| 112 | [Thomaschaos/Chaos](https://github.com/Thomaschaos/Chaos) | 2021-03-18 | 2021-01-18 |  |
| 113 | [tranthucbkv/Chaos](https://github.com/tranthucbkv/Chaos) | 2021-03-17 | 2021-01-18 |  |
| 114 | [uselesmagic/Chaos](https://github.com/uselesmagic/Chaos) | 2021-03-08 | 2021-01-18 |  |
| 115 | [gkalia7/Chaos](https://github.com/gkalia7/Chaos) | 2021-03-07 | 2024-05-13 |  |
| 116 | [listato/Chaos](https://github.com/listato/Chaos) | 2021-03-03 | 2021-01-18 |  |
| 117 | [Uncodedtech/Chaos](https://github.com/Uncodedtech/Chaos) | 2021-02-28 | 2023-10-17 |  |
| 118 | [vsrjav/Chaos](https://github.com/vsrjav/Chaos) | 2021-02-28 | 2023-10-17 |  |
| 119 | [Fernando-Rodrigo/Chaos](https://github.com/Fernando-Rodrigo/Chaos) | 2021-02-26 | 2026-05-28 |  |
| 120 | [theassyrian/Chaos](https://github.com/theassyrian/Chaos) | 2021-02-25 | 2021-01-18 |  |
| 121 | [tunaworks/Chaos](https://github.com/tunaworks/Chaos) | 2021-02-25 | 2021-01-18 |  |
| 122 | [hr004/Chaos](https://github.com/hr004/Chaos) | 2021-02-25 | 2021-01-18 |  |
| 123 | [TripackMcLovin/Chaos](https://github.com/TripackMcLovin/Chaos) | 2021-02-23 | 2021-01-18 |  |
| 124 | [giozu/Chaos](https://github.com/giozu/Chaos) | 2021-02-20 | 2021-01-18 |  |
| 125 | [TheSkallywag/Chaos](https://github.com/TheSkallywag/Chaos) | 2021-02-18 | 2021-01-18 |  |
| 126 | [HdVsha/Chaos](https://github.com/HdVsha/Chaos) | 2021-02-16 | 2021-01-18 |  |
| 127 | [kagreg/Chaos](https://github.com/kagreg/Chaos) | 2021-01-30 | 2021-01-18 |  |
| 128 | [gentmitch/Chaos](https://github.com/gentmitch/Chaos) | 2021-01-22 | 2021-01-18 |  |
| 129 | [Atrejoe/Chaos](https://github.com/Atrejoe/Chaos) | 2021-01-18 | 2021-01-18 |  |
| 130 | [FedeAi/Chaos](https://github.com/FedeAi/Chaos) | 2021-01-05 | 2020-10-28 |  |
| 131 | [bakiyaswanth/Chaos](https://github.com/bakiyaswanth/Chaos) | 2020-12-31 | 2020-10-28 |  |
| 132 | [ivanrome/Chaos](https://github.com/ivanrome/Chaos) | 2020-12-30 | 2020-10-28 |  |
| 133 | [Fersol/Chaos](https://github.com/Fersol/Chaos) | 2020-12-22 | 2020-10-28 |  |
| 134 | [iscigeek/Chaos](https://github.com/iscigeek/Chaos) | 2020-12-20 | 2020-10-28 |  |
| 135 | [muath-ye/Chaos](https://github.com/muath-ye/Chaos) | 2020-12-10 | 2020-10-28 | 1 |
| 136 | [Neahtid/Chaos](https://github.com/Neahtid/Chaos) | 2020-12-08 | 2020-10-28 |  |
| 137 | [fredymendezbustamante/Chaos](https://github.com/fredymendezbustamante/Chaos) | 2020-12-02 | 2020-10-28 |  |
| 138 | [npach/Chaos](https://github.com/npach/Chaos) | 2020-11-25 | 2020-10-28 |  |
| 139 | [qhq17/Chaos](https://github.com/qhq17/Chaos) | 2020-11-25 | 2020-10-28 |  |
| 140 | [Jayaudaykmar26589/Chaos](https://github.com/Jayaudaykmar26589/Chaos) | 2020-11-25 | 2020-10-28 |  |
| 141 | [maskrtnik01/Chaos](https://github.com/maskrtnik01/Chaos) | 2020-11-25 | 2020-10-28 |  |
| 142 | [L0j1k/Chaos](https://github.com/L0j1k/Chaos) | 2020-11-19 | 2020-10-28 |  |
| 143 | [siddchauhan77/Chaos](https://github.com/siddchauhan77/Chaos) | 2020-11-10 | 2020-10-28 |  |
| 144 | [faducoder/Chaos](https://github.com/faducoder/Chaos) | 2020-11-08 | 2020-10-28 |  |
| 145 | [markcatalysis/Chaos](https://github.com/markcatalysis/Chaos) | 2020-11-03 | 2020-10-28 |  |
| 146 | [jeffreymo572/Chaos](https://github.com/jeffreymo572/Chaos) | 2020-11-02 | 2020-10-28 |  |
| 147 | [Glynne-Dewar/Chaos](https://github.com/Glynne-Dewar/Chaos) | 2020-11-02 | 2020-10-28 |  |
| 148 | [koenigwilhelm/Chaos](https://github.com/koenigwilhelm/Chaos) | 2020-10-22 | 2020-02-18 |  |
| 149 | [thabsheerhussain/Chaos](https://github.com/thabsheerhussain/Chaos) | 2020-10-18 | 2020-02-18 |  |
| 150 | [sethupavan12/Chaos](https://github.com/sethupavan12/Chaos) | 2020-10-18 | 2025-02-19 | 1 |
| 151 | [LucasBNascimento/Chaos](https://github.com/LucasBNascimento/Chaos) | 2020-10-17 | 2020-02-18 |  |
| 152 | [erikfenriz/Chaos](https://github.com/erikfenriz/Chaos) | 2020-10-13 | 2020-02-18 |  |
| 153 | [rahul-pathak-12/Chaos](https://github.com/rahul-pathak-12/Chaos) | 2020-10-11 | 2020-02-18 |  |
| 154 | [chevrOm/Chaos](https://github.com/chevrOm/Chaos) | 2020-10-10 | 2020-02-18 |  |
| 155 | [TarunKrishhnaswamy/Chaos](https://github.com/TarunKrishhnaswamy/Chaos) | 2020-10-10 | 2020-02-18 |  |
| 156 | [SmellingSalt/Chaos](https://github.com/SmellingSalt/Chaos) | 2020-10-10 | 2020-02-18 |  |
| 157 | [EGanji/Chaos](https://github.com/EGanji/Chaos) | 2020-10-06 | 2020-02-18 |  |
| 158 | [Jiaqi-knight/Chaos](https://github.com/Jiaqi-knight/Chaos) | 2020-10-05 | 2020-02-18 |  |
| 159 | [freegliboracle/Chaos](https://github.com/freegliboracle/Chaos) | 2020-10-03 | 2020-02-18 |  |
| 160 | [AaronRGP/Chaos](https://github.com/AaronRGP/Chaos) | 2020-10-01 | 2020-10-01 |  |
| 161 | [eetrip/Chaos](https://github.com/eetrip/Chaos) | 2020-10-01 | 2020-02-18 |  |
| 162 | [mtulow/Chaos](https://github.com/mtulow/Chaos) | 2020-09-29 | 2020-10-28 |  |
| 163 | [dwillms/Chaos](https://github.com/dwillms/Chaos) | 2020-09-18 | 2020-02-18 |  |
| 164 | [Raulidze/Chaos](https://github.com/Raulidze/Chaos) | 2020-09-16 | 2020-02-18 |  |
| 165 | [CaptZ/Chaos](https://github.com/CaptZ/Chaos) | 2020-09-14 | 2020-02-18 |  |
| 166 | [prince206/Chaos](https://github.com/prince206/Chaos) | 2020-09-12 | 2022-04-28 |  |
| 167 | [tarunphilip93/Chaos](https://github.com/tarunphilip93/Chaos) | 2020-09-10 | 2020-02-18 |  |
| 168 | [robswyn/Chaos](https://github.com/robswyn/Chaos) | 2020-09-09 | 2020-02-18 |  |
| 169 | [ramenwang/Chaos](https://github.com/ramenwang/Chaos) | 2020-09-09 | 2020-02-18 |  |
| 170 | [VamuveTV/Chaos](https://github.com/VamuveTV/Chaos) | 2020-09-06 | 2020-02-18 |  |
| 171 | [jefcollier/Chaos](https://github.com/jefcollier/Chaos) | 2020-09-02 | 2020-02-18 |  |
| 172 | [sambacha/Chaos](https://github.com/sambacha/Chaos) | 2020-09-02 | 2020-02-18 |  |
| 173 | [mrdvince/Chaos](https://github.com/mrdvince/Chaos) | 2020-08-31 | 2020-02-18 |  |
| 174 | [talwarsridhar/Chaos](https://github.com/talwarsridhar/Chaos) | 2020-08-28 | 2020-02-18 |  |
| 175 | [StephenGenusa/Chaos](https://github.com/StephenGenusa/Chaos) | 2020-08-28 | 2020-08-29 |  |
| 176 | [daviz00/Chaos](https://github.com/daviz00/Chaos) | 2020-08-23 | 2020-08-23 |  |
| 177 | [Philmore971/Chaos](https://github.com/Philmore971/Chaos) | 2020-08-21 | 2020-02-18 |  |
| 178 | [a1ip/Chaos](https://github.com/a1ip/Chaos) | 2020-08-19 | 2020-09-24 | 1 |
| 179 | [denaleev/Chaos](https://github.com/denaleev/Chaos) | 2020-08-18 | 2020-02-18 |  |
| 180 | [Tahax09/Chaos](https://github.com/Tahax09/Chaos) | 2020-08-15 | 2020-02-18 |  |
| 181 | [slurmulon/Chaos](https://github.com/slurmulon/Chaos) | 2020-08-13 | 2020-02-18 | 1 |
| 182 | [majinshaoyuindustry/Chaos](https://github.com/majinshaoyuindustry/Chaos) | 2020-08-12 | 2020-02-18 |  |
| 183 | [rtorresca/Chaos](https://github.com/rtorresca/Chaos) | 2020-08-12 | 2020-02-18 |  |
| 184 | [jsolv/Chaos](https://github.com/jsolv/Chaos) | 2020-08-05 | 2020-02-18 |  |
| 185 | [romanWSgit/Chaos](https://github.com/romanWSgit/Chaos) | 2020-08-05 | 2020-02-18 |  |
| 186 | [harshshah93/Chaos](https://github.com/harshshah93/Chaos) | 2020-07-27 | 2020-02-18 |  |
| 187 | [ferbrunacci/Chaos](https://github.com/ferbrunacci/Chaos) | 2020-07-20 | 2020-02-18 |  |
| 188 | [voidp34r/Chaos](https://github.com/voidp34r/Chaos) | 2020-07-14 | 2022-06-22 |  |
| 189 | [CienciadeOtroCostal/Chaos](https://github.com/CienciadeOtroCostal/Chaos) | 2020-07-07 | 2020-02-18 |  |
| 190 | [matt783/Chaos](https://github.com/matt783/Chaos) | 2020-06-28 | 2020-02-18 |  |
| 191 | [mnmustafa1109/Chaos](https://github.com/mnmustafa1109/Chaos) | 2020-06-25 | 2020-02-18 |  |
| 192 | [ChadBailey/Chaos](https://github.com/ChadBailey/Chaos) | 2020-06-25 | 2020-02-18 |  |
| 193 | [ZIQIANG059/Chaos](https://github.com/ZIQIANG059/Chaos) | 2020-06-24 | 2020-02-18 |  |
| 194 | [kiaderouiche/Chaos](https://github.com/kiaderouiche/Chaos) | 2020-06-20 | 2020-02-18 |  |
| 195 | [Kralian/Chaos](https://github.com/Kralian/Chaos) | 2020-06-19 | 2020-02-18 |  |
| 196 | [nidhalrahali/Chaos](https://github.com/nidhalrahali/Chaos) | 2020-06-19 | 2020-02-18 |  |
| 197 | [pauloernestom/Chaos](https://github.com/pauloernestom/Chaos) | 2020-06-15 | 2020-02-18 |  |
| 198 | [mutwol/Chaos](https://github.com/mutwol/Chaos) | 2020-06-13 | 2020-02-18 |  |
| 199 | [Aveleyraa/Chaos](https://github.com/Aveleyraa/Chaos) | 2020-06-10 | 2020-02-18 |  |
| 200 | [Aypak/Chaos](https://github.com/Aypak/Chaos) | 2020-06-07 | 2020-02-18 |  |
| 201 | [imughal/Chaos](https://github.com/imughal/Chaos) | 2020-06-03 | 2020-02-18 |  |
| 202 | [emergx/Chaos](https://github.com/emergx/Chaos) | 2020-06-02 | 2020-02-18 |  |
| 203 | [5l1v3r1/Chaos-1](https://github.com/5l1v3r1/Chaos-1) | 2020-05-29 | 2020-02-18 |  |
| 204 | [mayanksuman/Chaos](https://github.com/mayanksuman/Chaos) | 2020-05-29 | 2020-02-18 |  |
| 205 | [VHKA1729/Chaos](https://github.com/VHKA1729/Chaos) | 2020-05-23 | 2020-02-18 |  |
| 206 | [jeffpalm/Chaos](https://github.com/jeffpalm/Chaos) | 2020-05-21 | 2020-02-18 |  |
| 207 | [ybasri58/Chaos](https://github.com/ybasri58/Chaos) | 2020-05-20 | 2020-02-18 |  |
| 208 | [rodrprincipe/Chaos](https://github.com/rodrprincipe/Chaos) | 2020-05-17 | 2020-02-18 |  |
| 209 | [jdellinger/Chaos](https://github.com/jdellinger/Chaos) | 2020-05-13 | 2020-02-18 |  |
| 210 | [leslieetubo/Chaos](https://github.com/leslieetubo/Chaos) | 2020-05-08 | 2020-02-18 |  |
| 211 | [ByStander-Ox/Chaos](https://github.com/ByStander-Ox/Chaos) | 2020-05-08 | 2020-02-18 |  |
| 212 | [ravi-kumar-1010/Chaos](https://github.com/ravi-kumar-1010/Chaos) | 2020-05-06 | 2020-02-18 |  |
| 213 | [UsiPusichka/Chaos](https://github.com/UsiPusichka/Chaos) | 2020-05-04 | 2020-02-18 |  |
| 214 | [Jossevdk/Chaos](https://github.com/Jossevdk/Chaos) | 2020-05-04 | 2020-02-18 |  |
| 215 | [osmanmx/Chaos](https://github.com/osmanmx/Chaos) | 2020-04-22 | 2020-02-18 |  |
| 216 | [lamprosmousselimis/Chaos](https://github.com/lamprosmousselimis/Chaos) | 2020-03-16 | 2020-02-18 |  |
| 217 | [AmauryUsiel/Chaos](https://github.com/AmauryUsiel/Chaos) | 2020-03-15 | 2020-02-18 |  |
| 218 | [suhaibmujahid/Chaos](https://github.com/suhaibmujahid/Chaos) | 2020-03-11 | 2020-08-14 |  |
| 219 | [blindenschrift/Chaos](https://github.com/blindenschrift/Chaos) | 2020-03-06 | 2020-02-18 |  |
| 220 | [Binardino/Chaos](https://github.com/Binardino/Chaos) | 2020-03-05 | 2020-02-18 |  |
| 221 | [jamj2000/Chaos](https://github.com/jamj2000/Chaos) | 2020-03-04 | 2020-02-18 |  |
| 222 | [dan6carrol/Chaos](https://github.com/dan6carrol/Chaos) | 2020-03-04 | 2020-02-18 |  |
| 223 | [BenHed18/Chaos](https://github.com/BenHed18/Chaos) | 2020-03-03 | 2020-02-18 |  |
| 224 | [pesnou1/Chaos](https://github.com/pesnou1/Chaos) | 2020-03-01 | 2020-02-18 |  |
| 225 | [DOSYCORPS/Chaos](https://github.com/DOSYCORPS/Chaos) | 2020-03-01 | 2020-02-18 |  |
| 226 | [QM-OpenSource/Chaos](https://github.com/QM-OpenSource/Chaos) | 2020-03-01 | 2020-02-18 |  |
| 227 | [MrMstislav/Chaos](https://github.com/MrMstislav/Chaos) | 2020-02-26 | 2020-02-18 |  |
| 228 | [5053s/Chaos](https://github.com/5053s/Chaos) | 2020-02-26 | 2020-02-18 |  |
| 229 | [mpicanco/Chaos](https://github.com/mpicanco/Chaos) | 2020-02-25 | 2020-02-18 |  |
| 230 | [Pranjalab/Chaos](https://github.com/Pranjalab/Chaos) | 2020-02-25 | 2020-02-18 |  |
| 231 | [davesam534/Chaos](https://github.com/davesam534/Chaos) | 2020-02-23 | 2020-02-18 |  |
| 232 | [pewarrenau/Chaos](https://github.com/pewarrenau/Chaos) | 2020-02-20 | 2020-02-18 |  |
| 233 | [johnjsb/Chaos](https://github.com/johnjsb/Chaos) | 2020-02-19 | 2020-02-18 |  |
| 234 | [KSethia/Chaos](https://github.com/KSethia/Chaos) | 2020-02-18 | 2020-02-18 |  |
| 235 | [pierfra-rocci/Chaos](https://github.com/pierfra-rocci/Chaos) | 2020-02-17 | 2021-11-15 |  |
| 236 | [ctociojosh/Chaos](https://github.com/ctociojosh/Chaos) | 2020-02-16 | 2020-02-04 |  |
| 237 | [Thamarai-Selvam/Chaos](https://github.com/Thamarai-Selvam/Chaos) | 2020-02-16 | 2020-02-04 |  |
| 238 | [bluecough/Chaos](https://github.com/bluecough/Chaos) | 2020-02-16 | 2020-02-04 |  |
| 239 | [CHATTG1/Chaos](https://github.com/CHATTG1/Chaos) | 2020-02-15 | 2020-02-04 |  |
| 240 | [nickzherdev/Chaos](https://github.com/nickzherdev/Chaos) | 2020-02-14 | 2020-03-08 |  |
| 241 | [SouadAli10/Chaos](https://github.com/SouadAli10/Chaos) | 2020-02-14 | 2020-02-04 |  |
| 242 | [lrvl/Chaos](https://github.com/lrvl/Chaos) | 2020-02-14 | 2020-02-04 |  |
| 243 | [AthiraDK/Chaos](https://github.com/AthiraDK/Chaos) | 2020-02-13 | 2020-02-04 |  |
| 244 | [thomascherickal/Chaos](https://github.com/thomascherickal/Chaos) | 2020-02-13 | 2020-02-04 | 1 |
| 245 | [vignesh0025/Chaos](https://github.com/vignesh0025/Chaos) | 2020-02-12 | 2020-02-04 |  |
| 246 | [billchenxi/Chaos](https://github.com/billchenxi/Chaos) | 2020-02-09 | 2020-02-09 |  |
| 247 | [awesome-archive/Chaos](https://github.com/awesome-archive/Chaos) | 2020-02-08 | 2020-02-04 |  |
| 248 | [quinn-parker/Chaos](https://github.com/quinn-parker/Chaos) | 2020-02-07 | 2020-02-04 |  |
| 249 | [CuteCow/Chaos](https://github.com/CuteCow/Chaos) | 2020-02-07 | 2020-02-04 |  |
| 250 | [Niarfe/Chaos](https://github.com/Niarfe/Chaos) | 2020-02-07 | 2020-02-04 |  |
| 251 | [wajdilsa/Chaos](https://github.com/wajdilsa/Chaos) | 2020-02-07 | 2020-02-04 |  |
| 252 | [vitalkhali/Chaos](https://github.com/vitalkhali/Chaos) | 2020-02-05 | 2020-02-04 |  |
| 253 | [raulc27/Chaos](https://github.com/raulc27/Chaos) | 2020-02-05 | 2020-02-04 |  |
| 254 | [KaidenJames944/Chaos](https://github.com/KaidenJames944/Chaos) | 2020-02-05 | 2020-02-04 |  |
| 255 | [trucnguyenlam/Chaos](https://github.com/trucnguyenlam/Chaos) | 2020-02-04 | 2020-01-31 |  |
| 256 | [gtrevg/Chaos](https://github.com/gtrevg/Chaos) | 2020-02-04 | 2020-01-31 |  |
| 257 | [kuvandjiev/Chaos](https://github.com/kuvandjiev/Chaos) | 2020-02-04 | 2020-01-31 |  |
| 258 | [TrendingTechnology/Chaos](https://github.com/TrendingTechnology/Chaos) | 2020-02-04 | 2020-01-31 |  |
| 259 | [thekunalsaini/Chaos](https://github.com/thekunalsaini/Chaos) | 2020-02-04 | 2020-01-31 |  |
| 260 | [tchigher/Chaos](https://github.com/tchigher/Chaos) | 2020-02-04 | 2020-01-31 |  |
| 261 | [lili2311/Chaos](https://github.com/lili2311/Chaos) | 2020-02-03 | 2026-02-10 |  |
| 262 | [mehrdad-shokri/Chaos](https://github.com/mehrdad-shokri/Chaos) | 2020-02-03 | 2020-08-19 |  |
| 263 | [andrews-quest/Chaos](https://github.com/andrews-quest/Chaos) | 2020-02-03 | 2020-01-31 |  |
| 264 | [jrriggs2124/Chaos](https://github.com/jrriggs2124/Chaos) | 2020-02-03 | 2020-01-31 |  |
| 265 | [learningasigoxyz/Chaos](https://github.com/learningasigoxyz/Chaos) | 2020-02-03 | 2020-01-31 |  |
| 266 | [gudfun3/Chaos](https://github.com/gudfun3/Chaos) | 2020-02-03 | 2020-01-31 |  |
| 267 | [hefv57/Chaos](https://github.com/hefv57/Chaos) | 2020-02-03 | 2020-01-31 |  |
| 268 | [hbcbh1999/Chaos](https://github.com/hbcbh1999/Chaos) | 2020-02-02 | 2020-01-31 |  |
| 269 | [rnz/Chaos](https://github.com/rnz/Chaos) | 2020-02-02 | 2020-01-31 |  |
| 270 | [andresR0410/Chaos](https://github.com/andresR0410/Chaos) | 2020-02-02 | 2020-01-31 |  |
| 271 | [sblisesivdin/Chaos](https://github.com/sblisesivdin/Chaos) | 2020-02-02 | 2020-01-31 |  |
| 272 | [camsvn/Chaos](https://github.com/camsvn/Chaos) | 2020-02-02 | 2020-01-31 |  |
| 273 | [SiddharthBPatel/Chaos](https://github.com/SiddharthBPatel/Chaos) | 2020-02-02 | 2020-01-31 |  |
| 274 | [VAR121/Chaos](https://github.com/VAR121/Chaos) | 2020-02-02 | 2020-01-31 |  |
| 275 | [jpablomch/Chaos](https://github.com/jpablomch/Chaos) | 2020-02-02 | 2020-01-31 |  |
| 276 | [Duudsonit/Chaos](https://github.com/Duudsonit/Chaos) | 2020-02-01 | 2020-01-31 |  |
| 277 | [hack121/Chaos](https://github.com/hack121/Chaos) | 2020-02-01 | 2020-01-31 |  |
| 278 | [mykhaliuk/Chaos](https://github.com/mykhaliuk/Chaos) | 2020-02-01 | 2020-01-31 |  |
| 279 | [Develektra/Chaos](https://github.com/Develektra/Chaos) | 2020-02-01 | 2020-01-31 |  |
| 280 | [victor8733/Chaos](https://github.com/victor8733/Chaos) | 2020-02-01 | 2020-01-31 |  |
| 281 | [kovacspityu/Chaos](https://github.com/kovacspityu/Chaos) | 2020-02-01 | 2020-01-31 |  |
| 282 | [Rikoshet-234/Chaos](https://github.com/Rikoshet-234/Chaos) | 2020-02-01 | 2020-01-31 |  |
| 283 | [cjdyer/Chaos](https://github.com/cjdyer/Chaos) | 2020-02-01 | 2020-01-31 |  |
| 284 | [stpkforce/Chaos](https://github.com/stpkforce/Chaos) | 2020-02-01 | 2020-01-31 |  |
| 285 | [ThomasQin2090/Chaos](https://github.com/ThomasQin2090/Chaos) | 2020-02-01 | 2020-01-31 |  |
| 286 | [nidhigoda/Chaos](https://github.com/nidhigoda/Chaos) | 2020-02-01 | 2020-01-31 |  |
| 287 | [bmihretu/Chaos](https://github.com/bmihretu/Chaos) | 2020-02-01 | 2020-01-31 |  |
| 288 | [sh1nu11bi/Chaos](https://github.com/sh1nu11bi/Chaos) | 2020-02-01 | 2020-01-31 |  |
| 289 | [hdquemada/Chaos](https://github.com/hdquemada/Chaos) | 2020-01-31 | 2021-08-24 |  |
| 290 | [artisticsynapse/Chaos](https://github.com/artisticsynapse/Chaos) | 2020-01-31 | 2020-01-31 |  |
| 291 | [brantrigo/Chaos](https://github.com/brantrigo/Chaos) | 2020-01-31 | 2020-01-31 |  |
| 292 | [shashwatroy/Chaos](https://github.com/shashwatroy/Chaos) | 2020-01-31 | 2020-01-31 |  |
| 293 | [jiejieTop/Chaos](https://github.com/jiejieTop/Chaos) | 2020-01-31 | 2020-01-31 |  |
| 294 | [AlexJuca/Chaos](https://github.com/AlexJuca/Chaos) | 2020-01-31 | 2020-01-31 |  |
| 295 | [laranea/Chaos](https://github.com/laranea/Chaos) | 2020-01-31 | 2020-01-31 |  |
| 296 | [Abhi011999/Chaos](https://github.com/Abhi011999/Chaos) | 2020-01-31 | 2020-01-31 |  |
| 297 | [nablabits/Chaos](https://github.com/nablabits/Chaos) | 2020-01-31 | 2020-02-01 |  |
| 298 | [bonomali/Chaos](https://github.com/bonomali/Chaos) | 2020-01-30 | 2020-01-30 |  |
| 299 | [lnfel/Chaos](https://github.com/lnfel/Chaos) | 2020-01-30 | 2020-01-30 |  |
| 300 | [hovikgas/Chaos](https://github.com/hovikgas/Chaos) | 2020-01-30 | 2020-01-30 |  |
| 301 | [Kritkaar/Chaos](https://github.com/Kritkaar/Chaos) | 2020-01-30 | 2020-01-30 |  |
| 302 | [marioskatsak/Chaos](https://github.com/marioskatsak/Chaos) | 2020-01-30 | 2020-01-30 |  |
| 303 | [cristianoenke/Chaos](https://github.com/cristianoenke/Chaos) | 2020-01-30 | 2020-01-30 |  |
| 304 | [maxim-levy/Chaos](https://github.com/maxim-levy/Chaos) | 2020-01-30 | 2020-01-30 |  |
| 305 | [ravikiranrao/Chaos](https://github.com/ravikiranrao/Chaos) | 2020-01-30 | 2020-01-30 |  |
| 306 | [abefukasawa/Chaos](https://github.com/abefukasawa/Chaos) | 2020-01-30 | 2020-01-30 |  |
| 307 | [misra-rahul/Chaos](https://github.com/misra-rahul/Chaos) | 2020-01-30 | 2020-01-30 |  |
| 308 | [PlasmaWolf/Chaos](https://github.com/PlasmaWolf/Chaos) | 2020-01-30 | 2020-01-30 |  |
| 309 | [ssthurai/Chaos](https://github.com/ssthurai/Chaos) | 2020-01-30 | 2020-01-30 |  |
| 310 | [ramrahul45/Chaos](https://github.com/ramrahul45/Chaos) | 2020-01-30 | 2026-03-01 |  |

## Where to see this on GitHub

- <https://github.com/jonnyhyman/Chaos/forks> -- the listing, with filters for period, active/inactive, starred and archived, and sorting by stars, recent update, open issues or open PRs. It paginates and the filters default to a narrow window, so it never shows all 310 at once.
- <https://github.com/jonnyhyman/Chaos/network/members> -- the flat list of the whole network.
- <https://github.com/jonnyhyman/Chaos/network> -- the commit graph. It only shows forks that actually diverged, which is why it looks nearly empty here.

## Regenerating this

The listing is four unauthenticated API calls, 100 per page. Unauthenticated requests are capped at 60 per hour per IP:

```bash
for p in 1 2 3 4; do
  curl -s "https://api.github.com/repos/jonnyhyman/Chaos/forks?per_page=100&page=$p" -o "forks_p$p.json"
done
```

To check whether a single fork is ahead:

```bash
curl -s "https://api.github.com/repos/jonnyhyman/Chaos/compare/master...OWNER:Chaos:master" | python -c "import json,sys; d=json.load(sys.stdin); print(d['status'], d['ahead_by'], d['behind_by'])"
```

Doing that for all 310 needs an authenticated token; 60 requests an hour does not get you far.
