exec(open('gen.py').read().split('for n in')[0])
S='/home/claude/capitallogs-site/images/articles/'
a1='japan-gdp-second-estimate-revision'; a2='sharp-kameyama-renesas-factory-conversion'
cols=['#9aa5b1','#2E6499','#2E6499','#2E6499']
chart(S+a1+'/chart-ja.png',['1次速報','大和総研','三菱総研','第一生命経済研'],[-0.1,0.2,0.1,-0.3],'実質GDP（前期比年率、%）',cols,'2026年7〜9月期：1次速報と2次速報の予測')
chart(S+a1+'/chart-en.png',['First estimate','Daiwa','MRI','Dai-ichi Life'],[-0.1,0.2,0.1,-0.3],'Real GDP (annualized, %)',cols,'Jul–Sep 2026: first estimate and second-estimate forecasts')
chart(S+a1+'/chart-zh.png',['第一次速报','大和总研','三菱综研','第一生命'],[-0.1,0.2,0.1,-0.3],'实际GDP（年率，%）',cols,'2026年7至9月：第一次速报与第二次速报预测')
c2=['#2E6499','#5b8fc7','#9aa5b1']
chart(S+a2+'/chart-ja.png',['堺→ソフトバンク','堺→KDDI','亀山北→トピア'],[1000,100,12],'億円',c2,'シャープの工場の売却額（公表分）','{:,.0f}')
chart(S+a2+'/chart-en.png',['Sakai→SoftBank','Sakai→KDDI','Kameyama N.→Topia'],[621.5,62.15,7.46],'$ million',c2,'Sale prices of Sharp factories (disclosed)','{:,.1f}')
chart(S+a2+'/chart-zh.png',['堺→软银','堺→KDDI','龟山北→Topia'],[621.5,62.15,7.46],'百万美元',c2,'夏普工厂出售金额（已公开）','{:,.1f}')
hero(S+a1+'/hero.jpg','GDP  1st −0.1%  →  2nd ?')
hero(S+a2+'/hero.jpg','LCD  →  AI chips / data centers')
