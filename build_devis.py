# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

A="Arial"; BLEU=RGBColor(0x1F,0x4E,0x79); ROUGE=RGBColor(0xC0,0x1A,0x1A); GRIS=RGBColor(0x80,0x80,0x80)
BLANC=RGBColor(0xFF,0xFF,0xFF); NOIR=RGBColor(0x22,0x22,0x22); VERT=RGBColor(0x1F,0x8A,0x4C)
OUT="/home/user/code-rouge/Devis_ANDRAGOPS_Cousin_Incendie.docx"

d=Document()
for s in d.sections:
    s.top_margin=Cm(1.4); s.bottom_margin=Cm(1.3); s.left_margin=Cm(1.9); s.right_margin=Cm(1.9)
d.styles['Normal'].font.name=A; d.styles['Normal'].font.size=Pt(10.5)

def run(p,t,sz=10.5,b=False,i=False,c=None,al=None):
    if al is not None:p.alignment=al
    r=p.add_run(t);r.font.name=A;r.font.size=Pt(sz);r.font.bold=b;r.font.italic=i
    if c:r.font.color.rgb=c
    return r
def para(t="",sz=10.5,b=False,i=False,c=None,al=None,after=4,before=0):
    p=d.add_paragraph();p.paragraph_format.space_after=Pt(after);p.paragraph_format.space_before=Pt(before)
    if t:run(p,t,sz,b,i,c,al)
    return p
def shade(cell,hexc):
    sh=OxmlElement('w:shd');sh.set(qn('w:val'),'clear');sh.set(qn('w:fill'),hexc);cell._tc.get_or_add_tcPr().append(sh)
def borders(cell,col="BFC8D6",sz=4):
    tcPr=cell._tc.get_or_add_tcPr();b=OxmlElement('w:tcBorders')
    for e in ("top","left","bottom","right"):
        el=OxmlElement('w:'+e);el.set(qn('w:val'),'single');el.set(qn('w:sz'),str(sz));el.set(qn('w:color'),col);b.append(el)
    tcPr.append(b)
def cell(c,t,sz=10,b=False,col=None,bg=None,al=WD_ALIGN_PARAGRAPH.LEFT):
    borders(c)
    if bg:shade(c,bg)
    p=c.paragraphs[0];p.alignment=al;p.paragraph_format.space_after=Pt(1);p.paragraph_format.space_before=Pt(1)
    r=p.add_run(t);r.font.name=A;r.font.size=Pt(sz);r.font.bold=b
    if col:r.font.color.rgb=col
    return c

# ===== EN-TETE =====
tbl=d.add_table(rows=1,cols=2)
lc,rc=tbl.rows[0].cells
run(lc.paragraphs[0],"ANDRAGOPS ACADÉMIE",15,True,c=BLEU)
run(lc.add_paragraph(),"Santé, sécurité au travail & secours d'urgence",9,c=GRIS)
run(lc.add_paragraph(),"Damien LEMORT — Co-porteur",9.5)
run(lc.add_paragraph(),"07 59 73 82 72 · info@andragops-academie.fr",9.5)
run(lc.add_paragraph(),"www.andragops-academie.fr · Strasbourg (67)",9.5)
run(lc.add_paragraph(),"Organisme de formation certifié Qualiopi",9,i=True,c=VERT)
pr=rc.paragraphs[0];pr.alignment=WD_ALIGN_PARAGRAPH.RIGHT
run(pr,"DEVIS",22,True,c=ROUGE)
run(rc.add_paragraph(),"N° DEV-2026-11-COUSIN-01",10,al=WD_ALIGN_PARAGRAPH.RIGHT)
run(rc.add_paragraph(),"Date : 29/08/2026",10,al=WD_ALIGN_PARAGRAPH.RIGHT)
run(rc.add_paragraph(),"Validité : 30 jours",10,al=WD_ALIGN_PARAGRAPH.RIGHT)
lc.width=Cm(11); rc.width=Cm(6.4)
para("",after=6)

# ===== CLIENT =====
ct=d.add_table(rows=1,cols=1);ct.alignment=WD_TABLE_ALIGNMENT.RIGHT
c=ct.rows[0].cells[0];shade(c,"F2F5F9");borders(c)
run(c.paragraphs[0],"CLIENT",9,True,c=GRIS)
run(c.add_paragraph(),"COUSIN GROUP",11,True,c=NOIR)
run(c.add_paragraph(),"À l'attention de Mme Pauline VALLÉE — Responsable RH",10)
run(c.add_paragraph(),"8 rue de l'Abbé Bonpain — 59117 Wervicq-Sud",10)
c.width=Cm(10)
para("",after=6)

# ===== OBJET =====
p=d.add_paragraph();run(p,"Objet : ",11,True,c=BLEU);run(p,"Formation Incendie — Équipier de Première Intervention (manipulation des extincteurs & RIA sur feux réels)",11)
para("Prestation en intra sur votre site de Wervicq-Sud · 2 journées · 8 sessions de 1 h 30 · environ 65 participants · période souhaitée : novembre 2026.",10,i=True,c=GRIS,after=8)

# ===== TABLEAU DEVIS =====
t=d.add_table(rows=1,cols=4);t.alignment=WD_TABLE_ALIGNMENT.CENTER
heads=["Désignation","Qté","P.U. HT","Total HT"]
for j,htxt in enumerate(heads):
    al=WD_ALIGN_PARAGRAPH.LEFT if j==0 else WD_ALIGN_PARAGRAPH.CENTER
    cell(t.rows[0].cells[j],htxt,10,True,BLANC,"1F4E79",al)
lignes=[
 ("Formation Incendie EPI — session de 1 h 30 (jusqu'à 8 participants) : manipulation extincteurs (eau, poudre, CO₂) et RIA, exercices d'extinction réelle sur générateur écologique. Matériel pédagogique et attestations inclus.","8","288,00 €","2 304,00 €"),
 ("Forfait déplacement & logistique — intervention groupée sur 2 jours (aller-retour Strasbourg ↔ Wervicq-Sud, hébergement, matériel).","1","596,00 €","596,00 €"),
]
for des,q,pu,tot in lignes:
    r=t.add_row()
    cell(r.cells[0],des,9.5)
    cell(r.cells[1],q,10,al=WD_ALIGN_PARAGRAPH.CENTER)
    cell(r.cells[2],pu,10,al=WD_ALIGN_PARAGRAPH.CENTER)
    cell(r.cells[3],tot,10,al=WD_ALIGN_PARAGRAPH.CENTER)
for row in t.rows:
    for k,w in enumerate([Cm(10.6),Cm(1.4),Cm(2.6),Cm(2.8)]):row.cells[k].width=w

para("",after=2)
# ===== TOTAUX =====
tt=d.add_table(rows=3,cols=2);tt.alignment=WD_TABLE_ALIGNMENT.RIGHT
def totrow(i,label,val,bg=None,bold=False,col=None,sz=10.5):
    cell(tt.rows[i].cells[0],label,sz,bold,col,bg,WD_ALIGN_PARAGRAPH.RIGHT)
    cell(tt.rows[i].cells[1],val,sz,bold,col,bg,WD_ALIGN_PARAGRAPH.CENTER)
totrow(0,"Total HT","2 900,00 €")
totrow(1,"TVA — exonération formation professionnelle (art. 261-4-4°a du CGI)","0,00 €")
totrow(2,"NET À PAYER","2 900,00 €",bg="1F4E79",bold=True,col=BLANC,sz=12)
for row in tt.rows:
    row.cells[0].width=Cm(11.0);row.cells[1].width=Cm(3.2)
para("Soit environ 44,60 € par participant — déplacement, matériel et attestations inclus.",9.5,i=True,c=VERT,al=WD_ALIGN_PARAGRAPH.RIGHT,before=2,after=8)

# ===== CE QUI EST INCLUS =====
p=d.add_paragraph();run(p,"Prestation incluse",11,True,c=BLEU)
for it in ["Formateur spécialisé + matériel complet (générateur de flammes écologique « feux propres », extincteurs pédagogiques eau/poudre/CO₂, RIA selon configuration).",
           "Jusqu'à 8 participants par session pour que chacun manipule réellement — 8 sessions sur 2 jours (≈ 65 personnes).",
           "Attestation individuelle de formation, émargement, et rapport d'intervention remis à l'employeur.",
           "Déplacement, hébergement et logistique inclus dans le forfait (aucun frais supplémentaire).",
           "Convention de formation conforme Qualiopi — prise en charge possible par votre OPCO (plan de développement des compétences)."]:
    pp=d.add_paragraph();pp.paragraph_format.left_indent=Cm(0.6);pp.paragraph_format.first_line_indent=Cm(-0.4);pp.paragraph_format.space_after=Pt(2)
    run(pp,"•  ",b=True,c=BLEU);run(pp,it,9.8)

# ===== CONDITIONS =====
p=d.add_paragraph();p.paragraph_format.space_before=Pt(6);run(p,"Conditions",11,True,c=BLEU)
for it in ["Dates : à convenir ensemble en novembre 2026. Lieu : intra, sur votre site de Wervicq-Sud.",
           "Prévoir une zone extérieure ou un espace adapté pour les exercices d'extinction sur feux réels.",
           "Devis valable 30 jours. Règlement à réception de facture. Convention et programme détaillé fournis à la commande.",
           "Possibilité d'inclure vos recyclages SST / MAC SST dans la même organisation — devis complémentaire sur demande."]:
    pp=d.add_paragraph();pp.paragraph_format.left_indent=Cm(0.6);pp.paragraph_format.first_line_indent=Cm(-0.4);pp.paragraph_format.space_after=Pt(2)
    run(pp,"•  ",b=True,c=BLEU);run(pp,it,9.8)

# ===== SIGNATURE =====
para("",after=4)
st=d.add_table(rows=1,cols=2);st.alignment=WD_TABLE_ALIGNMENT.CENTER
c0,c1=st.rows[0].cells
borders(c0);borders(c1)
run(c0.paragraphs[0],"Pour ANDRAGOPS Académie",9.5,True)
run(c0.add_paragraph(),"Damien LEMORT",9.5)
run(c0.add_paragraph(),"\n",9)
run(c1.paragraphs[0],"Bon pour accord — le client",9.5,True)
run(c1.add_paragraph(),"Date, nom, signature & cachet :",9.5)
run(c1.add_paragraph(),"\n\n",9)
c0.width=Cm(8.6);c1.width=Cm(8.6)

p=d.add_paragraph();p.paragraph_format.space_before=Pt(8)
run(p,"ANDRAGOPS Académie · Organisme de formation certifié Qualiopi · SIRET [à compléter] · N° de déclaration d'activité [à compléter] (ne vaut pas agrément de l'État) · TVA non applicable, formation professionnelle continue.",8,i=True,c=GRIS)

d.save(OUT)
print("OK ->",OUT)
