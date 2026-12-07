#!/usr/bin/env python3
"""Caeli · gera index.html (PT) e en/index.html (EN) a partir dos textos abaixo.

Rode:  python3 _fonte/build.py            (site final, indexável)
       python3 _fonte/build.py --previa   (prévia do GitHub Pages, com noindex)
CSS e JS ficam em assets/ e são editados direto.
"""
import html
import urllib.parse
import json
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PREVIA = '--previa' in sys.argv
DOMINIO = 'https://cesteduardo.github.io/caeli' if PREVIA else '{{PREENCHER_DOMINIO}}'

TEL = '(11) 92113-7835'
ZAP = '5511921137835'
ENDERECO = 'R. Cardoso de Almeida, 928 - Perdizes, São Paulo - SP, 05013-001'
MAPS = 'https://www.google.com/maps/search/?api=1&query=R.+Cardoso+de+Almeida,+928+-+Perdizes,+S%C3%A3o+Paulo+-+SP,+05013-001'
MAPA_EMBED = 'https://maps.google.com/maps?q=R.%20Cardoso%20de%20Almeida%2C%20928%20-%20Perdizes%2C%20S%C3%A3o%20Paulo&z=16&output=embed'

# ---------- fotos de resultado (id curto do arquivo, legenda, orientação do antes/depois) ----------
# h = lado a lado (Antes à esquerda, Depois à direita); v = em cima e embaixo; '' = foto única
RESULTADOS = [
    ('5a0be2', {'pt': 'Lipo de papada', 'en': 'Double chin reduction'}, 'h'),
    ('7cfa64', {'pt': 'Perfiloplastia', 'en': 'Profile harmonization'}, 'h'),
    ('0cc716', {'pt': 'Preenchimento labial', 'en': 'Lip filler'}, 'v'),
    ('305dc7', {'pt': 'Estética dental', 'en': 'Cosmetic dentistry'}, 'h'),
    ('63b8aa', {'pt': 'Rinomodelação', 'en': 'Non-surgical rhinoplasty'}, 'h'),
    ('de994c', {'pt': 'Restauração estética', 'en': 'Aesthetic restoration'}, 'h'),
    ('a49eba', {'pt': 'Aplicação de botox', 'en': 'Botox'}, 'h'),
    ('2fc278', {'pt': 'Reabilitação do sorriso', 'en': 'Smile rehabilitation'}, 'h'),
    ('22d56b', {'pt': 'Rinomodelação', 'en': 'Non-surgical rhinoplasty'}, 'h'),
    ('959efc', {'pt': 'Facetas', 'en': 'Veneers'}, 'h'),
    ('309553', {'pt': 'Harmonização do sorriso', 'en': 'Smile harmonization'}, 'h'),
    ('6ded49', {'pt': 'Preenchimento labial', 'en': 'Lip filler'}, ''),
    ('757a9c', {'pt': 'Estética dental', 'en': 'Cosmetic dentistry'}, 'h'),
    ('863d58', {'pt': 'Estética dental', 'en': 'Cosmetic dentistry'}, 'h'),
    ('90e61b', {'pt': 'Facetas', 'en': 'Veneers'}, ''),
    ('d8a609', {'pt': 'Clareamento dental', 'en': 'Teeth whitening'}, ''),
]

# ---------- tratamentos ----------
TRATAMENTOS = [
    {
        'id': 'harmonizacao', 'capa': '7cfa64',
        'pt': {
            'titulo': 'Harmonização facial',
            'resumo': 'Aplicação de botox e rinomodelação para realçar a beleza com naturalidade.',
            'texto': [
                'A harmonização facial tem como objetivo realçar a beleza natural, equilibrando os traços do rosto de forma sutil e proporcional.',
                'A Dra. Eliete Germana realiza os procedimentos com técnica, precisão e um olhar estético apurado, sempre priorizando resultados naturais e a individualidade de cada paciente.',
                'Os procedimentos são indicados para suavizar linhas de expressão, melhorar contornos faciais e proporcionar mais harmonia ao rosto. Todo o planejamento é feito de forma personalizada, respeitando as características de cada paciente e buscando um resultado leve, elegante e natural.',
            ],
            'lista': ['Aplicação de botox', 'Preenchimento labial', 'Rinomodelação', 'Perfiloplastia', 'Lipoaspiração de papada'],
        },
        'en': {
            'titulo': 'Facial harmonization',
            'resumo': 'Botox and non-surgical rhinoplasty to enhance your beauty, naturally.',
            'texto': [
                'Facial harmonization enhances natural beauty by balancing the features of the face in a subtle, proportional way.',
                'Dr. Eliete Germana performs every procedure with technique, precision and a refined aesthetic eye, always favoring natural results and the individuality of each patient.',
                'The procedures soften expression lines, refine facial contours and bring more harmony to the face. Every plan is personal, respecting each patient’s features and aiming for a light, elegant and natural result.',
            ],
            'lista': ['Botox', 'Lip filler', 'Non-surgical rhinoplasty', 'Profile harmonization', 'Double chin liposuction'],
        },
        'fotos': [('7cfa64', 'h'), ('22d56b', 'h'), ('a49eba', 'h'), ('63b8aa', 'h'), ('0cc716', 'v'), ('96fb9e', 'h')],
    },
    {
        'id': 'estetica', 'capa': 'f7b0c4',
        'pt': {
            'titulo': 'Estética dental',
            'resumo': 'Clareamento dental, facetas e harmonização do sorriso.',
            'texto': [
                'A estética dental tem como objetivo melhorar a aparência do sorriso de forma natural e harmoniosa, elevando a autoestima e a confiança do paciente.',
                'A Dra. Eliete Germana atua com técnicas modernas e personalizadas, sempre respeitando as características de cada pessoa para alcançar resultados equilibrados e de alta qualidade.',
            ],
            'lista': [
                'Clareamento dental: remove manchas e devolve a cor natural dos dentes, com um sorriso mais branco e iluminado de forma segura.',
                'Facetas dentárias: corrigem formato, cor e pequenos desalinhamentos, para um sorriso mais uniforme.',
                'Harmonização do sorriso: conjunto de técnicas que equilibram dentes e gengiva, com um resultado mais proporcional.',
            ],
        },
        'en': {
            'titulo': 'Cosmetic dentistry',
            'resumo': 'Teeth whitening, veneers and smile harmonization.',
            'texto': [
                'Cosmetic dentistry improves the look of your smile in a natural, harmonious way, raising self-esteem and confidence.',
                'Dr. Eliete Germana works with modern, personalized techniques, always respecting each person’s features to reach balanced, high-quality results.',
            ],
            'lista': [
                'Teeth whitening: removes stains and brings back the natural color of the teeth, for a whiter, brighter smile, safely.',
                'Dental veneers: correct shape, color and small misalignments, for a more even smile.',
                'Smile harmonization: a set of techniques that balance teeth and gums for a more proportional result.',
            ],
        },
        'fotos': [('f7b0c4', ''), ('27dacf', 'v'), ('0d4b3b', 'v'), ('7bda05', '')],
    },
    {
        'id': 'restauracoes', 'capa': '27dacf', 'pos': '50% 100%',
        'pt': {
            'titulo': 'Restaurações estéticas',
            'resumo': 'Recuperação de dentes danificados, devolvendo função e aparência natural.',
            'texto': [
                'As restaurações estéticas recuperam dentes danificados, devolvendo sua função e aparência de forma natural e harmoniosa.',
                'A Dra. Eliete Germana realiza os procedimentos com materiais de alta qualidade e técnicas modernas, buscando resultados discretos e duradouros.',
                'Esse tipo de tratamento é recomendado em casos de cáries, fraturas ou desgastes dentários. O objetivo é preservar ao máximo a estrutura natural do dente, garantindo conforto, estética e funcionalidade no dia a dia.',
            ],
            'lista': ['Cáries', 'Fraturas', 'Desgastes dentários'],
        },
        'en': {
            'titulo': 'Aesthetic restorations',
            'resumo': 'Repairing damaged teeth, bringing back function and a natural look.',
            'texto': [
                'Aesthetic restorations repair damaged teeth, bringing back their function and appearance in a natural, harmonious way.',
                'Dr. Eliete Germana uses high-quality materials and modern techniques, aiming for discreet, long-lasting results.',
                'This treatment is recommended for cavities, fractures or worn teeth. The goal is to preserve as much of the natural tooth as possible, with comfort, beauty and function every day.',
            ],
            'lista': ['Cavities', 'Fractures', 'Tooth wear'],
        },
        'fotos': [('bf6a92', 'h'), ('0df00e', 'h'), ('27dacf', 'v')],
    },
    {
        'id': 'implantes', 'capa': '062085',
        'pt': {
            'titulo': 'Implantes dentários',
            'resumo': 'Implantes para recuperar dentes perdidos com conforto e segurança.',
            'texto': [
                'Os implantes dentários são uma solução moderna e segura para a reposição de dentes perdidos, ajudando a recuperar a função, a estética e a confiança ao sorrir.',
                'O Dr. Caio Freitas, cirurgião-dentista parceiro, realiza os atendimentos com planejamento individualizado, buscando segurança, conforto e naturalidade em todas as etapas do tratamento.',
            ],
            'lista': ['Avaliação e planejamento para implantes', 'Implantes para reposição de dentes perdidos', 'Reabilitação estética e funcional do sorriso', 'Acompanhamento e orientação durante o tratamento'],
        },
        'en': {
            'titulo': 'Dental implants',
            'resumo': 'Implants to replace missing teeth with comfort and safety.',
            'texto': [
                'Dental implants are a modern, safe way to replace missing teeth, bringing back function, beauty and confidence when you smile.',
                'Dr. Caio Freitas, our partner dental surgeon, plans every case individually, aiming for safety, comfort and natural results at every step.',
            ],
            'lista': ['Implant assessment and planning', 'Implants to replace missing teeth', 'Aesthetic and functional smile rehabilitation', 'Follow-up and guidance throughout treatment'],
        },
        'fotos': [('062085', ''), ('089851', ''), ('8bcb48', ''), ('452e17', ''), ('830618', ''), ('e36801', ''), ('ecd32b', ''), ('91cd5a', ''), ('3f8823', ''), ('0f0fdb', ''), ('8da33b', ''), ('ed120e', '')],
        'caio': True,
    },
    {
        'id': 'cirurgias', 'capa': 'cf84ff',
        'pt': {
            'titulo': 'Cirurgias odontológicas',
            'resumo': 'Extração de siso, remoções e pequenos procedimentos cirúrgicos.',
            'texto': [
                'As cirurgias odontológicas são procedimentos realizados com segurança e precisão para tratar diferentes necessidades da saúde bucal.',
                'A Dra. Eliete Germana realiza atendimentos com foco no conforto do paciente, utilizando técnicas modernas e um cuidado totalmente humanizado em todas as etapas. Cada caso é avaliado de forma individual, garantindo um planejamento adequado e uma recuperação tranquila.',
            ],
            'lista': ['Extração de siso', 'Remoção de dentes comprometidos', 'Pequenos procedimentos cirúrgicos', 'Avaliação e acompanhamento pós-operatório'],
        },
        'en': {
            'titulo': 'Oral surgery',
            'resumo': 'Wisdom tooth extraction, removals and minor surgical procedures.',
            'texto': [
                'Oral surgery treats different oral health needs with safety and precision.',
                'Dr. Eliete Germana focuses on patient comfort, with modern techniques and fully human care at every step. Each case is assessed individually, for proper planning and a calm recovery.',
            ],
            'lista': ['Wisdom tooth extraction', 'Removal of compromised teeth', 'Minor surgical procedures', 'Post-operative assessment and follow-up'],
        },
        'fotos': [('cf84ff', ''), ('6b9e02', ''), ('d966cf', ''), ('526e22', '')],
    },
    {
        'id': 'proteses', 'capa': 'e9fa47', 'pos': '50% 100%',
        'pt': {
            'titulo': 'Próteses dentárias',
            'resumo': 'Coroas, pontes e reabilitação para mais conforto e segurança.',
            'texto': [
                'As próteses dentárias são soluções eficazes para recuperar a função, a estética e o conforto do sorriso.',
                'A Dra. Eliete Germana trabalha com planejamento individualizado, oferecendo opções que devolvem segurança ao falar, mastigar e sorrir.',
                'Indicadas para casos de perda ou comprometimento dentário, as próteses restauram a estrutura e a harmonia do sorriso. Cada tratamento é planejado de forma personalizada, garantindo encaixe adequado, conforto e um resultado natural.',
            ],
            'lista': ['Coroas dentárias', 'Pontes fixas', 'Reabilitação oral'],
        },
        'en': {
            'titulo': 'Dental prostheses',
            'resumo': 'Crowns, bridges and rehabilitation for more comfort and security.',
            'texto': [
                'Dental prostheses are effective solutions to bring back the function, beauty and comfort of your smile.',
                'Dr. Eliete Germana plans each case individually, with options that bring back confidence when you speak, chew and smile.',
                'Recommended for missing or compromised teeth, prostheses restore the structure and harmony of the smile. Each treatment is personal, for a proper fit, comfort and a natural result.',
            ],
            'lista': ['Dental crowns', 'Fixed bridges', 'Oral rehabilitation'],
        },
        'fotos': [('e9fa47', 'v')],
    },
]

T = {
    'pt': {
        'lang': 'pt-BR', 'og_locale': 'pt_BR', 'raiz': '', 'outra': 'en/', 'outra_rot': 'EN', 'outra_nome': 'English',
        'title': 'Caeli · Odontologia e harmonização facial em Perdizes, São Paulo',
        'desc': 'Odontologia estética, implantes e harmonização facial com a Dra. Eliete Germana (CRO 160065), na Rua Cardoso de Almeida, em Perdizes, São Paulo.',
        'pular': 'Pular para o conteúdo',
        'nav': [('tratamentos', 'Tratamentos'), ('sobre', 'Sobre'), ('resultados', 'Resultados'), ('local', 'Local'), ('agendar', 'Agendar')],
        'abas': [('inicio', 'Início'), ('tratamentos', 'Tratamentos'), ('resultados', 'Resultados'), ('local', 'Local'), ('agendar', 'Agendar')],
        'tema_claro': 'Modo claro', 'tema_escuro': 'Modo escuro', 'tema_rot': 'Alternar entre modo claro e escuro',
        'agendar_curto': 'Agendar avaliação',
        'h1': 'Transforme seu sorriso', 'h1_em': 'com naturalidade e segurança.',
        'h1_sub': 'Estética, funcionalidade e autoestima em um só lugar.',
        'cta': 'Agende sua avaliação', 'cta2': 'Conheça os tratamentos',
        'assina': 'Dra. Eliete Germana · CRO 160065',
        'vit_1': 'Harmonização facial', 'vit_1s': 'No consultório',
        'vit_2': 'Dra. Eliete Germana', 'vit_2s': 'Cirurgiã-dentista · CRO 160065',
        'vit_3': 'Perdizes', 'vit_3s': 'São Paulo, SP',
        'alt_1': 'Dra. Eliete Germana aplicando botox em uma paciente', 'alt_2': 'Retrato da Dra. Eliete Germana', 'alt_3': 'Fachada do consultório na Rua Cardoso de Almeida, em Perdizes',
        'faixa': ['Saúde', 'Estética', 'Bem-estar'],
        'trat_h': 'Serviços de excelência', 'trat_em': 'odontológica.',
        'trat_sub': 'Do sorriso à harmonia do rosto, cada plano é feito para você.',
        'saiba': 'Saiba mais',
        'proc': 'Procedimentos realizados',
        'casos': 'Casos reais',
        'sobre_h': 'Sobre a Dra.', 'sobre_em': 'Eliete Germana',
        'bio': [
            'Eliete Germana iniciou sua trajetória na odontologia ainda cedo, atuando como Auxiliar em Saúde Bucal, onde despertou sua paixão pelo cuidado com o sorriso.',
            'Hoje, como cirurgiã-dentista, atua nas áreas de odontologia geral, reabilitação e estética, sempre com foco em resultados naturais, funcionais e de alta qualidade.',
            'Com experiência em clínicas renomadas e mais de 5.000 atendimentos realizados em toda a Grande São Paulo, mantém-se em constante evolução profissional e atualmente realiza pós-graduação em Harmonização Orofacial.',
            'Seu compromisso é proporcionar mais confiança, bem-estar e sorrisos que realmente transformam vidas.',
        ],
        'num': [('+5.000', 'atendimentos realizados'), ('Grande SP', 'experiência em clínicas renomadas'), ('HOF', 'pós-graduação em Harmonização Orofacial')],
        'alt_sobre': 'Dra. Eliete Germana sentada no consultório',
        'caio_rot': 'Implantodontia', 'caio_nome': 'Dr. Caio Freitas', 'caio_cro': 'CRO 153891 · cirurgião-dentista parceiro',
        'caio_txt': [
            'O Dr. Caio Freitas é cirurgião-dentista, formado desde 2015, com atuação dedicada à reabilitação oral e à Implantodontia. Ao longo de sua trajetória, consolidou uma prática clínica pautada na excelência técnica, no atendimento humanizado e na busca constante por atualização científica.',
            'É especialista em Implantodontia pelo IBCMED e atua como residente em Cirurgia e Traumatologia Bucomaxilofacial no Hospital Israelita Albert Einstein, vivenciando casos de alta complexidade.',
            'Sua atuação integra planejamento digital, técnicas cirúrgicas modernas e protocolos baseados em evidências científicas, sempre com o objetivo de oferecer tratamentos seguros, previsíveis e personalizados.',
        ],
        'caio_curto': 'Implantes com o Dr. Caio Freitas, especialista em Implantodontia e residente no Hospital Israelita Albert Einstein.',
        'caio_link': 'Ver implantes',
        'alt_caio': 'Retrato do Dr. Caio Freitas',
        'porque_h': 'Por que escolher', 'porque_em': 'a Dra. Eliete?',
        'porque': ['Atendimento humanizado', 'Foco em estética e naturalidade', 'Atendimento personalizado', 'Cuidado do início ao pós-tratamento'],
        'res_h': 'Resultados reais', 'res_em': 'Naturais, como devem ser.',
        'antes': 'Antes', 'depois': 'Depois',
        'ant': 'Anterior', 'prox': 'Próxima',
        'ampliar': 'Ampliar foto',
        'local_h': 'Local de', 'local_em': 'atendimento.',
        'local_ref': '10 minutos da Praça Sílvio de Almeida',
        'maps': 'Abrir no Maps', 'tel_rot': 'Telefone', 'end_rot': 'Endereço',
        'mapa_tit': 'Mapa do consultório na Rua Cardoso de Almeida, 928',
        'ag_h': 'Seu sorriso é seu cartão de visitas.', 'ag_em': 'Cuide dele com quem entende.',
        'ag_sub': 'Preencha e continue a conversa pelo WhatsApp. A avaliação é o primeiro passo de qualquer tratamento.',
        'f_nome': 'Seu nome', 'f_nome_ph': 'Nome e sobrenome',
        'f_tel': 'WhatsApp', 'f_tel_ph': '(11) 99999-9999',
        'f_trat': 'Tenho interesse em',
        'f_outro': 'Ainda não sei',
        'f_enviar': 'Continuar no WhatsApp',
        'f_nota': 'Seus dados vão só na mensagem do WhatsApp.',
        'e_nome': 'Escreva seu nome.', 'e_tel': 'Informe um WhatsApp com DDD.', 'e_trat': 'Escolha uma opção.',
        'zap_msg': 'Olá! Sou {nome} e gostaria de agendar uma avaliação na Caeli. Interesse: {trat}. Meu WhatsApp: {tel}.',
        'zap_curto': 'Olá! Gostaria de agendar uma avaliação na Caeli.',
        'dlg_dica': 'Toque numa foto para ampliar', 'esc': 'Esc fechar', 'fechar': 'Fechar',
        'lb_dica': 'Use as setas para navegar',
        'rod_desc': 'Odontologia e harmonização facial em Perdizes, São Paulo.',
        'rod_resp': 'Responsável técnica: Dra. Eliete Germana, CRO 160065',
        'rod_nav': 'Navegação', 'rod_contato': 'Contato',
        'direitos': '© 2026 Caeli. Todos os direitos reservados.',
        'credito': 'Desenvolvido por',
        'zap_flut': 'Falar no WhatsApp',
    },
    'en': {
        'lang': 'en', 'og_locale': 'en_US', 'raiz': '../', 'outra': '../', 'outra_rot': 'PT', 'outra_nome': 'Português',
        'title': 'Caeli · Dentistry and facial harmonization in Perdizes, São Paulo',
        'desc': 'Cosmetic dentistry, implants and facial harmonization with Dr. Eliete Germana (CRO 160065), on Rua Cardoso de Almeida, Perdizes, São Paulo.',
        'pular': 'Skip to content',
        'nav': [('tratamentos', 'Treatments'), ('sobre', 'About'), ('resultados', 'Results'), ('local', 'Location'), ('agendar', 'Book')],
        'abas': [('inicio', 'Home'), ('tratamentos', 'Treatments'), ('resultados', 'Results'), ('local', 'Location'), ('agendar', 'Book')],
        'tema_claro': 'Light mode', 'tema_escuro': 'Dark mode', 'tema_rot': 'Switch between light and dark mode',
        'agendar_curto': 'Book a consultation',
        'h1': 'Transform your smile', 'h1_em': 'naturally and safely.',
        'h1_sub': 'Beauty, function and self-esteem in one place.',
        'cta': 'Book your consultation', 'cta2': 'Explore treatments',
        'assina': 'Dr. Eliete Germana · CRO 160065',
        'vit_1': 'Facial harmonization', 'vit_1s': 'At the office',
        'vit_2': 'Dr. Eliete Germana', 'vit_2s': 'Dental surgeon · CRO 160065',
        'vit_3': 'Perdizes', 'vit_3s': 'São Paulo, Brazil',
        'alt_1': 'Dr. Eliete Germana applying botox to a patient', 'alt_2': 'Portrait of Dr. Eliete Germana', 'alt_3': 'Front of the office on Rua Cardoso de Almeida, Perdizes',
        'faixa': ['Health', 'Beauty', 'Well-being'],
        'trat_h': 'Dental care', 'trat_em': 'of excellence.',
        'trat_sub': 'From your smile to the harmony of your face, every plan is made for you.',
        'saiba': 'Learn more',
        'proc': 'Procedures',
        'casos': 'Real cases',
        'sobre_h': 'About Dr.', 'sobre_em': 'Eliete Germana',
        'bio': [
            'Eliete Germana started in dentistry early, as an Oral Health Assistant, where her passion for caring for smiles was born.',
            'Today, as a dental surgeon, she works in general dentistry, rehabilitation and cosmetic dentistry, always focused on natural, functional, high-quality results.',
            'With experience in renowned clinics and more than 5,000 patients seen across Greater São Paulo, she keeps growing as a professional and is currently taking a postgraduate course in Orofacial Harmonization.',
            'Her commitment is to bring more confidence, well-being and smiles that truly change lives.',
        ],
        'num': [('5,000+', 'patients seen'), ('Greater SP', 'experience in renowned clinics'), ('HOF', 'postgrad in Orofacial Harmonization')],
        'alt_sobre': 'Dr. Eliete Germana seated at the office',
        'caio_rot': 'Implant dentistry', 'caio_nome': 'Dr. Caio Freitas', 'caio_cro': 'CRO 153891 · partner dental surgeon',
        'caio_txt': [
            'Dr. Caio Freitas has been a dental surgeon since 2015, dedicated to oral rehabilitation and implant dentistry. His clinical practice is built on technical excellence, human care and constant scientific updating.',
            'He is a specialist in Implant Dentistry from IBCMED and a resident in Oral and Maxillofacial Surgery at Hospital Israelita Albert Einstein, working with highly complex cases.',
            'His work brings together digital planning, modern surgical techniques and evidence-based protocols, always aiming for safe, predictable and personalized treatment.',
        ],
        'caio_curto': 'Implants with Dr. Caio Freitas, implant dentistry specialist and resident at Hospital Israelita Albert Einstein.',
        'caio_link': 'See implants',
        'alt_caio': 'Portrait of Dr. Caio Freitas',
        'porque_h': 'Why choose', 'porque_em': 'Dr. Eliete?',
        'porque': ['Human, attentive care', 'Focus on beauty and natural results', 'Personalized treatment', 'Care from the first visit to aftercare'],
        'res_h': 'Real results', 'res_em': 'Natural, as they should be.',
        'antes': 'Before', 'depois': 'After',
        'ant': 'Previous', 'prox': 'Next',
        'ampliar': 'Enlarge photo',
        'local_h': 'Where to', 'local_em': 'find us.',
        'local_ref': '10 minutes from Praça Sílvio de Almeida',
        'maps': 'Open in Maps', 'tel_rot': 'Phone', 'end_rot': 'Address',
        'mapa_tit': 'Map of the office at Rua Cardoso de Almeida, 928',
        'ag_h': 'Your smile is your calling card.', 'ag_em': 'Trust it to someone who knows.',
        'ag_sub': 'Fill in the form and continue the conversation on WhatsApp. A consultation is the first step of every treatment.',
        'f_nome': 'Your name', 'f_nome_ph': 'First and last name',
        'f_tel': 'WhatsApp', 'f_tel_ph': '(11) 99999-9999',
        'f_trat': 'I am interested in',
        'f_outro': 'Not sure yet',
        'f_enviar': 'Continue on WhatsApp',
        'f_nota': 'Your details only go into the WhatsApp message.',
        'e_nome': 'Please write your name.', 'e_tel': 'Please enter a WhatsApp number with area code.', 'e_trat': 'Please choose an option.',
        'zap_msg': 'Hello! I am {nome} and I would like to book a consultation at Caeli. Interest: {trat}. My WhatsApp: {tel}.',
        'zap_curto': 'Hello! I would like to book a consultation at Caeli.',
        'dlg_dica': 'Tap a photo to enlarge', 'esc': 'Esc to close', 'fechar': 'Close',
        'lb_dica': 'Use the arrow keys to browse',
        'rod_desc': 'Dentistry and facial harmonization in Perdizes, São Paulo.',
        'rod_resp': 'Clinical director: Dr. Eliete Germana, CRO 160065',
        'rod_nav': 'Menu', 'rod_contato': 'Contact',
        'direitos': '© 2026 Caeli. All rights reserved.',
        'credito': 'Developed by',
        'zap_flut': 'Chat on WhatsApp',
    },
}

GR_ICO = ('<svg class="gr-ico" viewBox="22.5 22 84 84" aria-hidden="true" focusable="false" style="display:inline-block;width:1.5em;height:1.5em;vertical-align:-.45em;margin-right:.4em;flex:none">'
          '<clipPath id="gr-ct"><rect x="-60" y="-60" width="220" height="107"/></clipPath><clipPath id="gr-cb"><rect x="-60" y="53" width="220" height="160"/></clipPath>'
          '<g transform="translate(25.3 24) scale(1.00125) translate(-16 -8.2)"><g fill="currentColor" transform="rotate(-22 50 50)"><g clip-path="url(#gr-ct)"><circle cx="60" cy="50" r="38"/></g>'
          '<g clip-path="url(#gr-cb)"><circle cx="50" cy="50" r="38"/></g></g></g></svg>')

ICO = {
    'zap': '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12.04 2a9.9 9.9 0 0 0-8.5 15l-1.4 5 5.2-1.36A9.9 9.9 0 1 0 12.04 2Zm0 18.1a8.2 8.2 0 0 1-4.18-1.15l-.3-.18-3.1.8.83-3-.2-.31a8.2 8.2 0 1 1 6.95 3.84Zm4.5-6.14c-.25-.12-1.46-.72-1.69-.8-.22-.08-.39-.12-.55.13-.16.24-.63.8-.77.96-.14.17-.29.19-.53.06a6.7 6.7 0 0 1-3.32-2.9c-.25-.43.25-.4.72-1.33.08-.16.04-.3-.02-.43l-.75-1.82c-.2-.48-.4-.41-.55-.42h-.47a.9.9 0 0 0-.65.3 2.7 2.7 0 0 0-.85 2.02 4.7 4.7 0 0 0 1 2.5 10.8 10.8 0 0 0 4.13 3.65c1.54.66 2.14.72 2.91.6.47-.07 1.46-.6 1.66-1.17.21-.58.21-1.07.15-1.18-.06-.1-.22-.16-.47-.28Z"/></svg>',
    'seta': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    'ant': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>',
    'prox': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>',
    'x': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
    'sol': '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
    'lua': '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z"/></svg>',
    'pin': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s7-6.1 7-11.5A7 7 0 0 0 5 9.5C5 14.9 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    'tel': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h3.5l1.7 4.3-2.2 1.4a11 11 0 0 0 6.3 6.3l1.4-2.2L20 15.5V19a1.5 1.5 0 0 1-1.6 1.5A16.5 16.5 0 0 1 3.5 5.6 1.5 1.5 0 0 1 5 4Z"/></svg>',
}
# ícones de linha para "por que escolher"
ICO_PQ = [
    '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10Z"/>',
    '<path d="M12 3l2.2 5.3L20 9l-4.3 3.8L17 18.5 12 15.6 7 18.5l1.3-5.7L4 9l5.8-.7Z"/>',
    '<circle cx="12" cy="8" r="3.5"/><path d="M5 20a7 7 0 0 1 14 0"/>',
    '<path d="M4 12a8 8 0 0 1 14-5.3M20 12a8 8 0 0 1-14 5.3"/><path d="M18 3v4h-4M6 21v-4h4"/>',
]
# ícones das abas do celular
ICO_ABAS = {
    'inicio': '<path d="M4 11l8-7 8 7v8a1 1 0 0 1-1 1h-4v-6h-6v6H5a1 1 0 0 1-1-1Z"/>',
    'tratamentos': '<path d="M12 3.5c-2.2-1.4-6.5-.9-6.5 3.6 0 3 1 5.2 1.6 8.4.4 2.4.9 4.5 2 4.5 1.4 0 1.3-4.6 2.9-4.6s1.5 4.6 2.9 4.6c1.1 0 1.6-2.1 2-4.5.6-3.2 1.6-5.4 1.6-8.4 0-4.5-4.3-5-6.5-3.6Z"/>',
    'resultados': '<rect x="3.5" y="5" width="17" height="14" rx="3"/><path d="M12 5v14"/>',
    'local': '<path d="M12 21s7-6.1 7-11.5A7 7 0 0 0 5 9.5C5 14.9 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>',
    'agendar': '<rect x="4" y="5" width="16" height="15" rx="3"/><path d="M8 3v4M16 3v4M4 10h16"/>',
}


def e(s):
    return html.escape(s, quote=True)


def svg_linha(corpo, tam=22):
    return (f'<svg width="{tam}" height="{tam}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{corpo}</svg>')


def foto_res(fid, ori, leg, t, raiz, grupo):
    tags = ''
    if ori:
        tags = (f'<span class="tag tag--a tag--{ori}">{t["antes"]}</span>'
                f'<span class="tag tag--d tag--{ori}">{t["depois"]}</span>')
    return (f'<button type="button" class="foto" data-lb="{grupo}" data-src="{raiz}assets/img/res/r-{fid}.webp" data-ori="{ori}" data-leg="{e(leg)}" aria-label="{t["ampliar"]}: {e(leg)}">'
            f'<img src="{raiz}assets/img/res/t-{fid}.webp" alt="{e(leg)}" loading="lazy" decoding="async">{tags}</button>')


def pagina(lg):
    t = T[lg]
    r = t['raiz']
    url = f'{DOMINIO}/' + ('en/' if lg == 'en' else '')
    url_pt, url_en = f'{DOMINIO}/', f'{DOMINIO}/en/'

    nav = ''.join(f'<a href="#{i}" data-secao="{i}">{e(n)}</a>' for i, n in t['nav'])
    abas = ''.join(
        f'<a class="abas__item" href="#{i}" data-secao="{i}"><span class="abas__ico">{svg_linha(ICO_ABAS[i], 22)}</span><span class="abas__txt">{e(n)}</span></a>'
        for i, n in t['abas'])

    tema = (f'<button type="button" class="tema" role="switch" aria-checked="false" aria-label="{e(t["tema_rot"])}" data-tema '
            f'data-claro="{e(t["tema_claro"])}" data-escuro="{e(t["tema_escuro"])}">'
            f'<span class="tema__trilho"><span class="tema__ico tema__ico--sol">{ICO["sol"]}</span><span class="tema__ico tema__ico--lua">{ICO["lua"]}</span>'
            f'<span class="tema__bola"></span></span></button>')
    idioma = f'<a class="idioma" href="{t["outra"]}" hreflang="{"en" if lg == "pt" else "pt-BR"}" lang="{"en" if lg == "pt" else "pt-BR"}" aria-label="{e(t["outra_nome"])}">{t["outra_rot"]}</a>'

    zap_curto = f'https://wa.me/{ZAP}?text=' + urllib.parse.quote(t['zap_curto'])

    # cartões de tratamento
    cartoes = []
    dialogos = []
    for tr in TRATAMENTOS:
        c = tr[lg]
        cartoes.append(
            f'<article class="trat" id="t-{tr["id"]}">'
            f'<span class="trat__foto"><img src="{r}assets/img/res/t-{tr["capa"]}.webp" alt="" loading="lazy" decoding="async" style="object-position:{tr.get("pos", "50% 50%")}"></span>'
            f'<div class="trat__corpo"><h3>{e(c["titulo"])}</h3><p class="trat__resumo">{e(c["resumo"])}</p>'
            f'<button type="button" class="trat__mais" data-abre="d-{tr["id"]}" aria-haspopup="dialog" aria-label="{t["saiba"]}: {e(c["titulo"])}">{t["saiba"]}<span class="seta-bola">{ICO["seta"]}</span></button></div></article>')
        fotos = ''.join(foto_res(fid, ori, c['titulo'], t, r, 'd-' + tr['id']) for fid, ori in tr['fotos'])
        caio = ''
        if tr.get('caio'):
            caio = (f'<div class="caio"><img class="caio__foto" src="{r}assets/img/dr-caio.webp" alt="{e(t["alt_caio"])}" width="520" height="1039" loading="lazy">'
                    f'<div><p class="caio__rot">{e(t["caio_rot"])}</p><h4>{e(t["caio_nome"])}</h4><p class="caio__cro">{e(t["caio_cro"])}</p>'
                    + ''.join(f'<p>{e(p)}</p>' for p in t['caio_txt']) + '</div></div>')
        dialogos.append(
            f'<dialog class="dlg" id="d-{tr["id"]}" aria-labelledby="d-{tr["id"]}-t">'
            f'<div class="dlg__cab"><h3 id="d-{tr["id"]}-t">{e(c["titulo"])}</h3><button type="button" class="dlg__x" data-fecha aria-label="{t["fechar"]}">{ICO["x"]}</button></div>'
            f'<div class="dlg__corpo">'
            + ''.join(f'<p>{e(p)}</p>' for p in c['texto'])
            + f'<h4>{t["proc"]}</h4><ul class="lista">' + ''.join(f'<li>{e(i)}</li>' for i in c['lista']) + '</ul>'
            + caio
            + f'<h4>{t["casos"]}</h4><div class="grade-fotos">{fotos}</div>'
            + f'<a class="btn btn--cheio" href="#agendar" data-fecha data-interesse="{e(c["titulo"])}">{t["cta"]}</a>'
            f'</div><div class="dlg__pe"><span>{t["dlg_dica"]}</span><kbd>{t["esc"]}</kbd></div></dialog>')

    resultados = ''.join(
        f'<li class="carrossel__item">{foto_res(fid, ori, leg[lg], t, r, "res")}<span class="foto__leg">{e(leg[lg])}</span></li>'
        for fid, leg, ori in RESULTADOS)

    numeros = ''.join(f'<li><strong>{e(n)}</strong><span>{e(s)}</span></li>' for n, s in t['num'])
    porque = ''.join(f'<li class="pq"><span class="pq__ico">{svg_linha(ICO_PQ[k], 24)}</span><span>{e(x)}</span></li>' for k, x in enumerate(t['porque']))
    faixa = ''.join(f'<span>{e(p)}</span>' for p in t['faixa'] * 6)

    opcoes = [tr[lg]['titulo'] for tr in TRATAMENTOS] + [t['f_outro']]
    chips = ''.join(
        f'<label class="chip"><input type="radio" name="trat" value="{e(o)}" required><span>{e(o)}</span></label>' for o in opcoes)

    nav_rod = ''.join(f'<li><a href="#{i}">{e(n)}</a></li>' for i, n in t['nav'])

    ld = {
        '@context': 'https://schema.org', '@type': 'Dentist', 'name': 'Caeli',
        'description': t['desc'], 'url': url, 'image': f'{DOMINIO}/assets/img/og.jpg', 'telephone': '+55 11 92113-7835',
        'address': {'@type': 'PostalAddress', 'streetAddress': 'R. Cardoso de Almeida, 928', 'addressLocality': 'São Paulo',
                    'addressRegion': 'SP', 'postalCode': '05013-001', 'addressCountry': 'BR'},
        'areaServed': 'São Paulo',
        'employee': [{'@type': 'Person', 'name': 'Eliete Germana', 'jobTitle': 'Cirurgiã-dentista'},
                     {'@type': 'Person', 'name': 'Caio Freitas', 'jobTitle': 'Cirurgião-dentista'}],
        'availableService': [{'@type': 'MedicalProcedure', 'name': tr[lg]['titulo']} for tr in TRATAMENTOS],
    }

    robots = '<meta name="robots" content="noindex, nofollow">' if PREVIA else '<meta name="robots" content="index, follow, max-image-preview:large">'

    textos_js = {k: t[k] for k in ('e_nome', 'e_tel', 'e_trat', 'zap_msg', 'ant', 'prox', 'fechar', 'antes', 'depois', 'esc', 'lb_dica')}
    textos_js['zap'] = ZAP

    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
{robots}
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="pt-BR" href="{url_pt}">
<link rel="alternate" hreflang="en" href="{url_en}">
<link rel="alternate" hreflang="x-default" href="{url_pt}">
<meta name="theme-color" content="#f3f6f8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0e1318" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Caeli">
<meta property="og:locale" content="{t['og_locale']}">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMINIO}/assets/img/og.jpg">
<meta property="og:image:width" content="1000">
<meta property="og:image:height" content="525">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}assets/img/icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,300..700&display=swap">
<link rel="preload" as="image" href="{r}assets/img/dra-retrato.webp" fetchpriority="high">
<link rel="stylesheet" href="{r}assets/css/site.css">
<script>try{{var m=localStorage.getItem('caeli-tema');if(m==='escuro')document.documentElement.dataset.tema='escuro'}}catch(_){{}}</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="pular" href="#conteudo">{t['pular']}</a>

<header class="topo">
  <div class="topo__in">
    <a class="marca" href="#inicio" aria-label="Caeli">Caeli</a>
    <nav class="nav liquido" aria-label="{t['rod_nav']}"><span class="liquido__gota" aria-hidden="true"></span>{nav}</nav>
    <div class="topo__acoes">{idioma}{tema}<a class="btn btn--p topo__cta" href="#agendar">{t['agendar_curto']}</a></div>
  </div>
</header>

<main id="conteudo">
  <section class="heroi" id="inicio">
    <div class="wrap">
      <h1>{t['h1']}<em>{t['h1_em']}</em></h1>
      <p class="heroi__sub">{t['h1_sub']}</p>
      <div class="heroi__acoes">
        <a class="btn" href="#agendar">{t['cta']}</a>
        <a class="btn btn--claro" href="#tratamentos">{t['cta2']}</a>
      </div>
      <div class="vitrine">
        <figure class="vit vit--lado"><span class="vit__foto vit__foto--alfa"><img src="{r}assets/img/atendimento.webp" alt="{e(t['alt_1'])}" width="492" height="715"></span>
          <figcaption class="vit__leg"><strong>{t['vit_1']}</strong><span>{t['vit_1s']}</span></figcaption></figure>
        <figure class="vit vit--meio"><span class="vit__foto"><img src="{r}assets/img/dra-retrato.webp" alt="{e(t['alt_2'])}" width="1000" height="1500" fetchpriority="high"></span>
          <figcaption class="vit__leg"><strong>{t['vit_2']}</strong><span>{t['vit_2s']}</span></figcaption></figure>
        <figure class="vit vit--lado"><span class="vit__foto"><img src="{r}assets/img/fachada.webp" alt="{e(t['alt_3'])}" width="523" height="650"></span>
          <figcaption class="vit__leg"><strong>{t['vit_3']}</strong><span>{t['vit_3s']}</span></figcaption></figure>
      </div>
    </div>
    <div class="faixa" aria-hidden="true"><div class="faixa__trilho">{faixa}</div><div class="faixa__trilho">{faixa}</div></div>
  </section>

  <section class="sec" id="tratamentos">
    <div class="wrap">
      <div class="cab"><h2>{t['trat_h']}<em>{t['trat_em']}</em></h2><p>{t['trat_sub']}</p></div>
      <div class="trats">{''.join(cartoes)}</div>
    </div>
  </section>

  <section class="sec sec--sobre" id="sobre">
    <div class="wrap sobre">
      <figure class="sobre__foto"><img src="{r}assets/img/dra-sentada.webp" alt="{e(t['alt_sobre'])}" width="1000" height="1500" loading="lazy"></figure>
      <div class="sobre__txt">
        <h2>{t['sobre_h']}<em>{t['sobre_em']}</em></h2>
        {''.join(f'<p>{e(p)}</p>' for p in t['bio'])}
        <ul class="numeros">{numeros}</ul>
        <button type="button" class="parceiro" data-abre="d-implantes" aria-haspopup="dialog">
          <img src="{r}assets/img/dr-caio.webp" alt="" width="520" height="1039" loading="lazy">
          <span><strong>{t['caio_nome']}</strong><span>{t['caio_curto']}</span></span>
          <span class="seta-bola">{ICO['seta']}</span>
        </button>
      </div>
    </div>
    <div class="wrap">
      <div class="cab cab--menor"><h2>{t['porque_h']}<em>{t['porque_em']}</em></h2></div>
      <ul class="pqs">{porque}</ul>
    </div>
  </section>

  <section class="sec" id="resultados">
    <div class="wrap">
      <div class="cab"><h2>{t['res_h']}<em>{t['res_em']}</em></h2></div>
      <div class="carrossel" data-carrossel>
        <ul class="carrossel__trilho" tabindex="0">{resultados}</ul>
        <div class="carrossel__setas">
          <button type="button" class="seta" data-ant aria-label="{t['ant']}">{ICO['ant']}</button>
          <button type="button" class="seta" data-prox aria-label="{t['prox']}">{ICO['prox']}</button>
        </div>
      </div>
    </div>
  </section>

  <section class="sec" id="local">
    <div class="wrap">
      <div class="cab"><h2>{t['local_h']}<em>{t['local_em']}</em></h2></div>
      <div class="local">
        <div class="local__mapa"><iframe title="{e(t['mapa_tit'])}" src="{MAPA_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
        <div class="local__info">
          <img class="local__fachada" src="{r}assets/img/fachada.webp" alt="{e(t['alt_3'])}" width="523" height="650" loading="lazy">
          <div class="local__dados">
            <p class="local__linha">{ICO['pin']}<span><strong>{t['end_rot']}</strong>{e(ENDERECO)}<small>{t['local_ref']}</small></span></p>
            <p class="local__linha">{ICO['tel']}<span><strong>{t['tel_rot']}</strong><a href="tel:+5511921137835">{TEL}</a></span></p>
            <div class="local__acoes">
              <a class="btn btn--claro" href="{MAPS}" target="_blank" rel="noopener">{t['maps']}</a>
              <a class="btn btn--zap" href="{zap_curto}" target="_blank" rel="noopener">{ICO['zap']}WhatsApp</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="sec sec--agendar" id="agendar">
    <div class="wrap">
      <div class="cab"><h2>{t['ag_h']}<em>{t['ag_em']}</em></h2><p>{t['ag_sub']}</p></div>
      <form class="form" id="form" novalidate>
        <div class="campo">
          <label for="f-nome">{t['f_nome']}</label>
          <input id="f-nome" name="nome" type="text" autocomplete="name" inputmode="text" placeholder="{t['f_nome_ph']}" required maxlength="80" aria-describedby="e-nome">
          <p class="erro" id="e-nome" aria-live="polite"></p>
        </div>
        <div class="campo">
          <label for="f-tel">{t['f_tel']}</label>
          <input id="f-tel" name="tel" type="tel" autocomplete="tel-national" inputmode="numeric" placeholder="{t['f_tel_ph']}" required aria-describedby="e-tel">
          <p class="erro" id="e-tel" aria-live="polite"></p>
        </div>
        <fieldset class="campo campo--chips">
          <legend>{t['f_trat']}</legend>
          <div class="chips">{chips}</div>
          <p class="erro" id="e-trat" aria-live="polite"></p>
        </fieldset>
        <button class="btn btn--cheio" type="submit">{ICO['zap']}{t['f_enviar']}</button>
        <p class="form__nota">{t['f_nota']}</p>
      </form>
    </div>
  </section>
</main>

<footer class="rodape">
  <div class="wrap rodape__in">
    <div class="rodape__col">
      <a class="marca marca--rod" href="#inicio">Caeli</a>
      <p>{t['rod_desc']}</p>
      <p class="rodape__resp">{t['rod_resp']}</p>
    </div>
    <nav class="rodape__col" aria-label="{t['rod_nav']}"><h2>{t['rod_nav']}</h2><ul>{nav_rod}</ul></nav>
    <div class="rodape__col"><h2>{t['rod_contato']}</h2>
      <p><a href="{MAPS}" target="_blank" rel="noopener">{e(ENDERECO)}</a></p>
      <p><a href="tel:+5511921137835">{TEL}</a></p>
    </div>
  </div>
  <div class="wrap rodape__base">
    <span>{t['direitos']}</span>
    <span class="credito">{t['credito']} <a href="https://grbrands.com.br" target="_blank" rel="noopener">{GR_ICO}GR Brands<span class="ponto-gr">.</span></a></span>
  </div>
</footer>

<a class="zap-flut" href="{zap_curto}" target="_blank" rel="noopener" aria-label="{t['zap_flut']}">{ICO['zap']}</a>

<nav class="abas liquido" aria-label="{t['rod_nav']}"><span class="liquido__gota" aria-hidden="true"></span>{abas}</nav>

{''.join(dialogos)}

<dialog class="lb" id="lb" aria-label="{t['ampliar']}">
  <div class="lb__cab"><span class="lb__leg" data-lb-leg></span><span class="lb__num" data-lb-num></span><button type="button" class="dlg__x" data-fecha aria-label="{t['fechar']}">{ICO['x']}</button></div>
  <div class="lb__palco"><button type="button" class="seta lb__ant" data-lb-ant aria-label="{t['ant']}">{ICO['ant']}</button>
    <figure class="lb__fig"><img alt="" data-lb-img><span class="tag tag--a" data-lb-a>{t['antes']}</span><span class="tag tag--d" data-lb-d>{t['depois']}</span></figure>
    <button type="button" class="seta lb__prox" data-lb-prox aria-label="{t['prox']}">{ICO['prox']}</button></div>
  <div class="dlg__pe"><span>{t['lb_dica']}</span><kbd>{t['esc']}</kbd></div>
</dialog>

<script>window.CAELI={json.dumps(textos_js, ensure_ascii=False)};</script>
<script src="{r}assets/js/site.js" defer></script>
</body>
</html>
'''


def main():
    (RAIZ / 'index.html').write_text(pagina('pt'), encoding='utf-8')
    (RAIZ / 'en').mkdir(exist_ok=True)
    (RAIZ / 'en' / 'index.html').write_text(pagina('en'), encoding='utf-8')
    robots = 'User-agent: *\nDisallow: /\n' if PREVIA else f'User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n'
    (RAIZ / 'robots.txt').write_text(robots, encoding='utf-8')
    (RAIZ / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + ''.join(f'  <url><loc>{DOMINIO}/{p}</loc><xhtml:link rel="alternate" hreflang="pt-BR" href="{DOMINIO}/"/><xhtml:link rel="alternate" hreflang="en" href="{DOMINIO}/en/"/></url>\n' for p in ('', 'en/'))
        + '</urlset>\n', encoding='utf-8')
    print('ok', 'prévia' if PREVIA else 'final')


main()
