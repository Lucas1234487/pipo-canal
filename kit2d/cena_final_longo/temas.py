"""Os três temas. Um tema é só um dicionário: copie, mude o que quiser e passe em final_longo.monta(tema=...)."""
import letras as T
TEMAS = {
 "serio": dict(cenario="serio", intensidade=1.0, entrada="cai", escuro="#0D0805", meio="#7A4A12", luz="#FFCB57", clarao="#FFB62E", disco=(1545, 262, 168),
    palavras=("CURTE", "SEGUE", "COMENTA"), palavra_fb="AMOU?", fonte=T.LARGA, cap=98, letra="ouro", balao="#F7E3AE", balao_eco=True, luz_pipo="contra", dessat=0.0,
    falas=[("Se você gostou, curte.", "+6%", "-3Hz"), ("Segue o PipoPop.", "+6%", "-3Hz"), ("E comenta:", "+2%", "-3Hz"), ("Que tema você quer ver por aqui?", "+2%", "-3Hz")], fala_fb=("Se você gostou,", "+4%", "-3Hz"),
    legenda=("semi", 40, "#FFFFFF", "#FFC54A"), faixa=0, passo=1, desfoque=True, grao=.020, vinheta=.42, brilho=.40, zoom=1.0, voz="pt-BR-AntonioNeural", som="serio"),
 "cinema": dict(cenario="cinema", intensidade=.45, entrada="luz", escuro="#0A0B0D", meio="#6A6860", luz="#EFE6D2", disco=(1545, 262, 168),
    palavras=("CURTA", "SIGA", "CONTE"), palavra_fb="AMOU?", fonte=T.ROMANA, cap=96, letra="luz", balao="#B9B2A2", balao_eco=False, luz_pipo="contra", dessat=.55,
    falas=[("Se você gostou, curta.", "+0%", "-5Hz"), ("Siga o PipoPop.", "+0%", "-5Hz"), ("E conte nos comentários:", "-2%", "-5Hz"), ("Que história você quer ver aqui?", "-4%", "-5Hz")], fala_fb=("Se você gostou,", "+0%", "-5Hz"),
    legenda=("lato", 34, "#E9E4D8", "#E9E4D8"), faixa=138, passo=1, desfoque=True, grao=.036, vinheta=.50, brilho=.30, zoom=.80, voz="pt-BR-AntonioNeural", som="cinema"),
 "papel": dict(cenario="papel", intensidade=1.0, entrada="cai", ceu="#4F8387", ceu2="#7FB0AE", creme="#EFE2C6", areia="#D9B27C", terra="#B9683A", verde="#3F7A52", musgo="#8CB06A", petroleo="#1F5560", laranja="#EE6A24", amarelo="#F2B33A", vinho="#8E1F2B", clarao="#F2B33A", disco=(1545, 262, 168), luz="#FFF3D8",
    palavras=("CURTE", "SEGUE", "COMENTA"), palavra_fb="AMOU?", fonte=T.LARGA, cap=96, letra="papel", balao="#FBF3E1", balao_eco=False, luz_pipo="papel", dessat=0.0,
    falas=[("Se você gostou, curte.", "+8%", "-1Hz"), ("Segue o PipoPop.", "+8%", "-1Hz"), ("E comenta:", "+4%", "-1Hz"), ("Que tema você quer ver por aqui?", "+4%", "-1Hz")], fala_fb=("Se você gostou,", "+6%", "-1Hz"),
    legenda=("cartao", 36, "#1E2630", "#D9500F"), faixa=0, passo=2, desfoque=False, grao=.008, vinheta=.16, brilho=0.0, zoom=1.0, voz="pt-BR-AntonioNeural", som="papel"),
 "3d": dict(cenario="tres_d", intensidade=1.0, entrada="cai", creme="#EFE2C6", laranja="#EE6A24", amarelo="#F2B33A", clarao="#F2B33A", disco=(1545, 262, 168), luz="#FFF3D8",
    palavras=("CURTE", "SEGUE", "COMENTA"), palavra_fb="AMOU?", fonte=T.POP, cap=98, letra="papel", balao="#FBF3E1", balao_eco=False, luz_pipo="papel", dessat=0.0, amostras=5, sol=(46, 0, -38), cores3d={},
    falas=[("Se você gostou, curte.", "+6%", "-2Hz"), ("Segue o PipoPop.", "+6%", "-2Hz"), ("E comenta:", "+2%", "-2Hz"), ("Que tema você quer ver por aqui?", "+2%", "-2Hz")], fala_fb=("Se você gostou,", "+4%", "-2Hz"),
    legenda=("cartao", 36, "#1E2630", "#D9500F"), faixa=0, passo=2, desfoque=False, grao=.006, vinheta=.24, brilho=0.0, zoom=1.0, voz="pt-BR-AntonioNeural", som="seis_notas"),
}
