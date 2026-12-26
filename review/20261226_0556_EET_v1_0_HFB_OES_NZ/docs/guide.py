"""Generate the EN/ZH print guide. Use python guide.py [optional local Chromium binary]."""
from pathlib import Path
import sys,csv
from playwright.sync_api import sync_playwright
d=Path(__file__).resolve().parent
r=d.parent
base='https://github.com/gezhuang0717/'
oes=base+'OES_202612/blob/d7da0a7b610e316b661a9ac06f13584e1cd0ac9d/'
web=base+'gezhuang0717.github.io/blob/15f76f5cfd70edb64ba6af0d02d29468722a25f1/'
iaea='https://github.com/IAEA-NDS/RIPL-4/blob/ef97ec77008f2728da708221abfacf4ad01ef08a/masses/mass-hfb27.dat'
def href(label,url):return f'<a href="{url}">{label}</a>'
def table(headers,rows):
 return '<table><thead><tr>'+''.join(f'<th>{x}</th>' for x in headers.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(c)+'</td>' for c in row)+'</tr>' for row in rows)+'</tbody></table>'
def fig(k,c):return f'<figure><img src="../figures/{k}_{lang}.svg"><figcaption>{c}</figcaption></figure>'
def h(title,body):return '<h2>'+title+'</h2><p>'+body+'</p>'
def box(s):return '<aside>'+s+'</aside>'
def p(s):return '<p>'+s+'</p>'
def page(k,title,sub,content,foot):
 i=len(pages)+1
 pages.append(f'<section lang="{tag}"><header><b>{k}</b><span>26 DEC 2026 &nbsp; / &nbsp; {lang}</span></header><main><h1>{title}</h1><div class="top">{sub}</div>{content}</main><footer><div>{foot}</div><b>{i:02} / 08</b></footer></section>')
html='''<!doctype html><html><meta charset="utf-8"><title>HFB mass tables • OES and N ≈ Z | 核质量表与论文审阅</title>
<style>@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#142f46;font:10.45pt/1.39 'Liberation Sans','Noto Sans CJK SC',sans-serif}section{width:210mm;height:296.8mm;padding:13mm 16.5mm 14mm;position:relative;break-after:page;background:white}section:last-child{break-after:auto}header,footer{display:flex;justify-content:space-between;font-size:8.6pt;align-items:center;color:#0c6a71}header{border-top:3px solid #006c74;padding-top:7px;letter-spacing:1.15px}footer{position:absolute;bottom:10mm;left:16.5mm;right:16.5mm;border-top:1px solid #aebec4;padding-top:6px;color:#425870;font-size:8.35pt}h1{font-size:23pt;line-height:1.16;letter-spacing:-.6px;margin:17px 0 9px;color:#102e48}h2{font-size:12.4pt;line-height:1.25;color:#075e69;margin:14px 0 4px}p{margin:5px 0 7px}.top{color:#25465c;font-size:12.05pt;line-height:1.36;margin:0 0 12px}a{color:#066675;text-decoration:underline;text-underline-offset:2px}figure{margin:10px 0 9px}figure img{width:100%;display:block}figcaption,.sm{font-size:9.1pt;color:#40566a;line-height:1.32}figcaption{margin-top:5px}table{border-collapse:collapse;width:100%;font-size:10pt;font-variant-numeric:tabular-nums;margin:10px 0 10px}td,th{padding:4.7px 8px;border-bottom:1px solid #d1dce0;text-align:right}th{background:#e2eef0;color:#124356}td:first-child,th:first-child{text-align:left}aside{background:#edf5f4;border-left:3px solid #007478;padding:10px 12px;margin:12px 0 8px}sub,sup{line-height:0}b{font-weight:700}section[lang="zh"]{line-height:1.52;font-size:10.4pt}section[lang="zh"] h1{letter-spacing:0}section[lang="zh"] h2{margin-top:16px}.refs{font-size:9.4pt;margin-top:12px;line-height:1.6}section[lang="zh"] table{line-height:1.36} @media screen{body{background:#dee5e9}section{margin:16px auto}}</style>'''
pages=[]
with open(r/'results/examples.csv') as f: samples={(row['A'],row['quantity']):row for row in csv.DictReader(f)}
for lang,tag in [('EN','en'),('ZH','zh')]:
 def L(a,b):return a if lang=='EN' else b
 links=[href(L('25 Dec handoff','12 月 25 日交接记录'),oes+'HANDOFF.md'),href('hfb17.txt',web+'tools/data/massmodels/hfb17.txt'),href('make_mass_models.py',web+'tools/make_mass_models.py'),href('RIPL-4',iaea)]
 refs=[href(name,'https://doi.org/10.1103/'+doi) for name,doi in [('BSk17','PhysRevLett.102.152503'),('BSk24','PhysRevC.88.024308'),('BSk27','PhysRevC.88.061302')]]
 page(L('01   /   AUTHOR REVIEW     •     MASS TABLES','01   /   作者审阅     •     质量表'),
 L('Replace the old HFB-17 table','更换网站原有的 HFB-17 质量表'),
 L('The website file contains two different numerical patterns. Keep the original as evidence and recalculate any exports made with the old HFB-17 option. Both papers can keep their HFB-27 calculations.','网站旧表在两个质子数区间分别与不同模型吻合。保留原始记录，重算旧版 HFB-17 选项导出的结果。两篇论文均可保留原有 HFB-27 计算。'),
 table(L('Old file by Z|Numerical match|Within 5 keV|RMS (keV)|Equal β₂','旧表 Z 范围|匹配模型|偏差 ≤ 5 keV|均方根差 (keV)|β₂ 相同'),[['8 – 109','HFB-24','8,281 / 8,281','2.898','8,281'],['110 – 124','HFB-27 · RIPL-4','1,704 / 1,704','1.556','1,704']])+
 fig('identity',L('Each fraction uses only overlapping nuclei. At Z = 110 all 111 masses match RIPL-4 exactly. None is within 15 keV of the adopted HFB-24 edition. These tests establish numerical agreement. The assembly history is unknown.','各元素仅统计与相应模型重叠的核素。在 Z = 110，111 个质量全部与 RIPL-4 相同，与选用的 HFB-24 相差均超过 15 keV。数值一致性可以验证，原表的具体拼接过程仍未知。'))+
 h(L('Why the 25 December diagnosis was nearly right','为什么交接记录中的判断接近正确'),
 L('Among 2,592 common unflagged AME2026 nuclei, 2,588 old predictions agree with HFB-24 within 15 keV (99.85%). Only 127 agree with HFB-17. The old generator attached the HFB-17 citation to a TALYS-derived filename without checking the masses.','在 AME2026 共同覆盖且无 # 标记的 2,592 个核素中，旧表有 2,588 个与 HFB-24 的偏差不超过 15 keV（99.85%），与 HFB-17 符合的只有 127 个。旧生成程序根据 TALYS 来源的文件名分配 HFB-17 引文，未检查数值身份。'))+
 h(L('Which editions to keep','选用的版本'),
 L('HFB-17 has 8,388 finite masses agreeing exactly between O2scl and LISE++. Leave ²⁵⁵Db blank. Preserve the 8,392-row HFB-24 edition confirmed in three other distributions. The alternative O2scl HFB-24 differs by 327.7 keV RMS on 8,388 shared nuclei. Direct retrieval from ULB was unavailable.','O2scl 和 LISE++ 的 HFB-17 有 8,388 个有效质量逐一吻合。²⁵⁵Db 保持空缺。保留经另外三套分发表核对的 8,392 行 HFB-24。O2scl 的另一版 HFB-24 在 8,388 个共同核素上相差 327.7 keV（均方根）。此次未能从 ULB 直接下载原表。'))+
 box(L('<b>Paper check.</b> Every populated HFB-27 input matches the April 2024 RIPL-4 theoretical column, 8,507 in OES and 5,545 in N ≈ Z. Neither active model comparison uses the disputed website option.','<b>论文核查。</b> 两篇论文的 HFB-27 非空输入逐项等于 2024 年 4 月 RIPL-4 理论质量列，OES 共 8,507 项，N ≈ Z 共 5,545 项。两篇论文的主模型比较均未调用有问题的网站选项。'))+
 '<div class="refs">'+ ' &nbsp; · &nbsp; '.join(links)+'<br>Goriely, Chamel &amp; Pearson &nbsp; / &nbsp; '+ ' &nbsp; · &nbsp; '.join(refs)+'</div>',
 L('Review v1.0   /   Proposed corrections   /   No website deployment','作者审阅稿 v1.0   /   更正建议   /   网站尚未部署'))
 def diff(a,k):return format(float(samples[a,k]['HFB17_minus_old']),'+,g').replace('-','−')
 rows=[[n,*[diff(a,k) for k in ('me','d2n','oes_ro_n')]] for a,n in zip('56 80 94 100 132 208'.split(),'⁵⁶Ni ⁸⁰Zr ⁹⁴Ag ¹⁰⁰Sn ¹³²Sn ²⁰⁸Pb'.split())]
 page(L('02   /   WEBSITE     •     NUMERICAL CHECK','02   /   网站     •     数值复核'),
 L('Start with tin at N = 82','先看 N = 82 的锡同位素'),
 L('For ¹³²Sn the neutron OES increment moves from 1,231 to <b>1,370 keV</b>. HFB-24 gives 1,225 keV and RIPL-4 HFB-27 gives 1,075.5 keV. AME2026 gives 1,276.44 ± 2.66 keV with all four covariance inputs available.','¹³²Sn 的中子 OES 增量由 1,231 变为 <b>1,370 keV</b>。HFB-24 给出 1,225 keV，RIPL-4 HFB-27 给出 1,075.5 keV。AME2026 的结果为 1,276.44 ± 2.66 keV，四个质量均有协方差信息。'),
 fig('impact',L('Left, unflagged AME2026 inputs and two model series. Right, RMS of the corrected minus old prediction on complete measured inputs for each filter. The measured errors are small on this scale. Model uncertainties are unspecified.','左图比较无 # 标记的 AME2026 和新旧两套理论结果。右图按各滤波量所需的完整实测样本计算新旧预言之差的均方根。此纵轴尺度下实测误差很小。模型不确定度未给出。'))+
 h(L('Signed shifts in keV','有符号变化量，单位 keV'),L('Each entry is recovered HFB-17 minus the old prediction. These examples include theoretical values even when AME inputs are missing or extrapolated, as for ⁹⁴Ag.','各项为恢复后的 HFB-17 减去旧表结果。表内包括实验输入缺失或含外推值时的理论结果，例如 ⁹⁴Ag。'))+
 table(L('Nucleus|Mass excess|δ₂ₙ|R<sub>n</sub><sup>OES</sup>','核素|质量过剩|δ₂ₙ|R<sub>n</sub><sup>OES</sup>'),rows)+
 p(L('On 2,592 shared unflagged nuclei the RMS mass shift is <b>362.32 keV</b>. Of 2,136 complete neutron increments, <b>638 change sign</b> and the RMS shift is 408.32 keV. The four-model paper uses a different intersection of input masses.','2,592 个无 # 标记的共同核素上，质量变化的均方根为 <b>362.32 keV</b>。2,136 个输入完整的中子增量中有 <b>638 个变号</b>，均方根变化为 408.32 keV。论文中四模型比较采用另一组共同样本。'))+
 box(L('<b>Reproduce the value.</b> At fixed Z, subtract Δₙ⁽³⁾(N−2) from Δₙ⁽³⁾(N). The shared m(N−1) cancels. With neutral-atom mass excess m, the result is','<b>手算核查。</b> 固定 Z，以 Δₙ⁽³⁾(N) 减去 Δₙ⁽³⁾(N−2)。共有的 m(N−1) 正好抵消。取中性原子的质量过剩 m，结果为')+'<br><b>R<sub>n</sub><sup>OES</sup> = (−1)<sup>N</sup> [m(N+1) − 2m(N) + 2m(N−2) − m(N−3)] / 2.</b>')+
 p(L('In the patched local chart select the Sn / Sb / Te manuscript example for this filter, then <b>Compare on chain</b>. Check the two model columns in the CSV and confirm that their uncertainty fields are empty.','在本地修订版核素图选择 Sn / Sb / Te 的此项论文示例，点击<b>链图比较</b>。核对导出 CSV 的两列模型值，确认模型不确定度为空。')),
 'results/examples.csv &nbsp; / &nbsp; results/impact.csv &nbsp; / &nbsp; tests/browser.log')
 page(L('03   /   OES     •     22 DECEMBER REVISION','03   /   OES     •     12 月 22 日修订稿'),
 L('Keep the effect. Narrow the explanation.','保留观测结果，收窄机制解释'),
 L('The larger odd-neutron fluctuations survive a stricter shell exclusion. State the selection in the abstract. Give the secondary test alongside the original result in the supplement.','更严格地排除壳闭合附近的质量后，奇中子涨落较大的结论依然成立。建议在摘要注明选择条件，并在补充材料中并列报告两种选择的结果。'),
 table(L('Selection|Pairs|SD(odd) / SD(even)|95% interval','选择条件|配对数|奇偶标准差比|95% 区间'),[
 [L('Archived sample','存档样本'),'1,525','1.324','1.075 – 1.606'],[L('Revision, N − Z ≥ 4','修订稿，N − Z ≥ 4'),'1,480','1.403','1.221 – 1.598'],[L('Also exclude magic input N','再剔除触及幻数 N 的质量组'),'1,418','1.480','1.317 – 1.653']])+
 p(L('Resampling 20,000 times by whole Z chains preserves overlapping masses. The plotted pair sits at N + ½, while its masses span N − 3 to N + 2. Hence 62 pairs still touch a magic number. The odd lag correlation of −0.125 disfavors the single independent odd-energy mechanism (−½). Other contributions remain possible.','按整条同位素链重采样 20,000 次，保留共享质量的影响。配对横坐标为 N + ½，实际质量从 N − 3 到 N + 2，因此仍有 62 对触及幻数。奇中子的滞后相关为 −0.125，不支持仅由独立奇中子能量产生的极限值 −½。其他贡献仍有可能。'))+
 h(L('Fig. 6   /   Separate valley depth from asymmetry','图 6   /   区分谷深与不对称性'),L('The fall plus rise is positive at N = 50, 82 and 126. With paired chains and seven-comparison Bonferroni intervals, only N = 126 resolves the difference between the two sides, +110.7 [28.2, 193.2] keV. At N = 82 the interval reaches −2.8 keV.','在 N = 50、82 和 126，下降量与回升量之和均为正。对相同链配对并按七项比较做 Bonferroni 校正后，仅 N = 126 两侧差值明确为正，为 +110.7 [28.2, 193.2] keV。N = 82 的区间下限为 −2.8 keV。'))+
 h(L('Fig. S33   /   Which measurements separate all four predictions?','图 S33   /   哪些测量有望区分四个模型？'),L('Assume a new standard mass uncertainty of 100 keV. For coefficient w and independent known inputs, use u² = u₀² + (100w)² in keV². Triangles mark a closest pair separated by more than 2u.','假定新测质量的标准不确定度为 100 keV，系数为 w，其余已知输入相互独立。以 keV² 为单位，u² = u₀² + (100w)²。三角形表示最近两项预言的间距超过 2u。'))+
 fig('precision',L('Each point represents one missing mass per panel, retaining its largest model range. The horizontal axis is logarithmic. The vertical scale is linear near zero and logarithmic above 0.1. Theory errors and correlations are omitted.','每幅图中每个点对应一个待测质量，保留该质量所对应的最大模型极差。横轴为对数坐标。纵轴在零附近为线性，超过 0.1 后为对数。此处未计理论误差和相关性。'))+
 box(L('<b>Target choice.</b> A mass for ⁷⁸Zr would complete the ⁸⁰Zr gap with 375.5 keV minimum separation. For ²⁰⁶Pt the full spread is 2,182.3 keV but the closest pair differs by only 46 keV. Use this screen for planning and then check covariance, theory errors and experimental feasibility.','<b>选靶建议。</b> 测量 ⁷⁸Zr 可补全 ⁸⁰Zr 壳隙，最近模型间距为 375.5 keV。对 ²⁰⁶Pt，模型极差虽达 2,182.3 keV，最近间距仅 46 keV。建议先按此筛选，再评估协方差、理论误差和实验可行性。')),
 href(L('Original OES revision','OES 原修订稿'),oes+'Revision%202026-12-22/manuscript/'+lang+'/OES_'+lang+'.pdf')+' &nbsp; / &nbsp; papers/OES/OES_review_'+lang+'.md')
 page(L('04   /   N ≈ Z     •     25 DECEMBER DRAFT','04   /   N ≈ Z     •     12 月 25 日稿'),
 L('Lead with the measured α gap','以实测质量得到的 α 壳隙为主线'),
 L('The diagonal curvature is 5.308 MeV at ⁵⁶Ni, 0.318 MeV at ⁸⁰Zr and 9.092 MeV at ¹⁰⁰Sn. It cancels the W(A)|N−Z| term along N = Z. Mixed neutron–proton contributions remain, so a small curvature alone cannot exclude a deformed shell gap.','⁵⁶Ni、⁸⁰Zr 和 ¹⁰⁰Sn 的对角曲率分别为 5.308、0.318 和 9.092 MeV。沿 N = Z，W(A)|N−Z| 项消失，但中子与质子的混合贡献仍然存在。仅凭小曲率不能排除形变壳隙。'),
 h(L('1    Correct the two numerical errors before circulation','1    传阅前先更正两处数值错误'),L('Two scripts wrote different quantities under the same key. Separately, a copied mass dictionary dropped the shared ¹⁰⁴Te–¹⁰⁰Sn α-decay covariance in the sensitivity calculation.','两个脚本使用同一个键名存储不同的物理量。另外，敏感性计算复制质量字典后，遗漏了 ¹⁰⁴Te 与 ¹⁰⁰Sn 通过 α 衰变引入的协方差。'))+
 table(L('Quantity|Original|Corrected','物理量|原值|修订值'),[
 [L('Sec. V C · isospin E₂/E₁','第 V C 节 · 同位旋 E₂/E₁'),'1.30 – 3.19','2.96 – 3.19'],
 [L('Sec. X B · ¹⁰⁰Sn/⁹⁸Cd','第 X B 节 · ¹⁰⁰Sn/⁹⁸Cd'),'1.30 – 1.45','1.30 – 1.45'],
 ['u[δ<sub>α</sub>(¹⁰⁰Sn)]','0.544 MeV','0.256 MeV'],['u[R<sub>α</sub>(¹⁰⁰Sn)]','0.545 MeV','0.257 MeV']])+
 p(L('The main α-gap values stay unchanged. Let T, C and S be the mass excesses of ¹⁰⁴Te, ⁹⁶Cd and ¹⁰⁰Sn. With the sole shared link T = S + ME(⁴He) + Qα, Cov(T,S) = Var(S). The variance of T + C − 2S therefore contains −4 Cov(T,S). Other AME correlations remain unmodeled.','正文的 α 壳隙数值保持不变。设 T、C、S 分别为 ¹⁰⁴Te、⁹⁶Cd、¹⁰⁰Sn 的质量过剩。只计共同约束 T = S + ME(⁴He) + Qα 时，Cov(T,S) = Var(S)，所以 T + C − 2S 的方差中含 −4 Cov(T,S)。此处仍未包括其他 AME 相关性。'))+
 h(L('2    Present the ¹⁰⁰Sn mass as a conditional prediction','2    将 ¹⁰⁰Sn 质量列为有条件的预言'),L('Combining the two mass estimates with fixed weights gives −56.577 MeV. The error depends on the assumed correlation ρ. These are sensitivity scenarios. Calibration choices and centroid systematics could add uncertainty.','固定两项估计的权重，合并得到 −56.577 MeV。下列不确定度取决于假设的误差相关系数 ρ，属于敏感性试验。标定方案和质心系统误差还可能增加不确定度。'))+
 table(L('Assumed ρ|0|0.5|1','假定的 ρ|0|0.5|1'),[[L('Standard uncertainty (MeV)','标准不确定度 (MeV)'),'0.113','0.133','0.150']])+
 p(L('The GT fit has 76.3 keV training RMS. Holding out all tin isotopes gives 121.5 keV RMS and a −56.610 MeV estimate. Only A = 60 has both isospin rungs measured. Mark fitted and analog energies in the other nine ratios.','GT 拟合的训练均方根误差为 76.3 keV。整条锡链留出后为 121.5 keV，质量预言为 −56.610 MeV。仅 A = 60 的两个同位旋能级均为实测，应标识另九项比值中的拟合及类比估计能量。'))+
 h(L('3    Decide how far to generalize','3    限定可推广的范围'),L('Adding ⁴⁰Ca to five chosen closures changes the sample SD of the additivity remainder from 0.172 to 1.041 MeV. Publish the eligibility rule and show excluded cases. In Fig. S7 retain the open symbol for the central point, where four of nine filters use mirror estimates.','在五个选定的闭壳核中加入 ⁴⁰Ca 后，可加性余项的样本标准差由 0.172 增为 1.041 MeV。建议公开选取规则及排除的个例。图 S7 中心点的九个滤波量有四个使用镜像估计，应保留空心标记。'))+
 box(L('<b>Next experimental test.</b> Prioritize an independent ¹⁰⁰Sn mass with approximately 100 keV precision and a state-resolved ⁹⁸In test. Keep the 2.2σ claim conditional until shared systematics and branch assignments are included.','<b>下一步实验。</b> 优先考虑精度约 100 keV 的独立 ¹⁰⁰Sn 质量测量和 ⁹⁸In 分态检验。在计入共同系统误差和衰变分支指认前，2.2σ 差异须附带条件。')),
 href(L('Original N ≈ Z draft','N ≈ Z 原稿'),oes+'N%20equals%20Z%20paper/manuscript/'+lang+'/NZ_'+lang+'.pdf')+' &nbsp; / &nbsp; papers/NZ/NZ_review_'+lang+'.md')
o=d/'guide.html'
o.write_text(html+''.join(pages)+'</body></html>',encoding='utf-8')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=sys.argv[1] if len(sys.argv)>1 else None,args=['--no-sandbox'])
 q=b.new_page()
 q.goto(o.as_uri())
 q.emulate_media(media='print')
 q.evaluate('document.fonts.ready')
 gaps=q.evaluate('''() => Array.from(document.querySelectorAll('section'),s=>s.querySelector('footer').getBoundingClientRect().top-s.querySelector('main').getBoundingClientRect().bottom)''')
 print('Content-to-footer gaps (CSS px)',gaps)
 assert q.evaluate('Array.from(document.images).every(i=>i.complete && i.naturalWidth)')
 q.pdf(path=str(d/'HFB_OES_Review_EN_ZH.pdf'),print_background=True,prefer_css_page_size=True)
 b.close()
 if min(gaps)<10:raise RuntimeError('Tight page')
