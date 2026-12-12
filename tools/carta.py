"""Carta real extraída de Treatwell (12/12/2026): id de servicio (m), id de opción (o), precio y duración.
k = clave interna usada en la web y en la cesta de reserva."""

def S(k, m, o, n, p, d, g, txt='', img=''):
    return dict(k=k, m=m, o=o, n=n, p=p, d=d, g=g, txt=txt, img=img)

G = 'assets/img/g/'
CARTA = [
 # Cejas con hilo
 S('hilo-diseno', 'TR4597752', '8673896', 'Diseño de cejas con hilo', 20, 20, 'Cejas con hilo', 'Visagismo + depilación con hilo: forma estudiada para armonizar con tu rostro.', G+'C0w9J1ioxWU_02.webp'),
 S('hilo-mujer', 'TR6655501', '12643878', 'Depilación de cejas con hilo', 20, 20, 'Cejas con hilo', 'Limpieza y definición respetando tu forma natural. Ideal para mantenimiento.', G+'C0w9J1ioxWU_01.webp'),
 S('hilo-threading', 'TR6655520', '12643900', 'Threading express de cejas', 15, 20, 'Cejas con hilo', 'Arranca el vello de raíz sin irritar como la cera. Resultado de 2 a 4 semanas.', G+'C0w9J1ioxWU_03.webp'),
 S('hilo-cejas-labio', 'TP7362188', '13974465', 'Cejas + labio superior con hilo', 26, 30, 'Cejas con hilo', 'El combo más pedido: cejas perfiladas y labio superior impecable.', G+'C0w9J1ioxWU_02.webp'),
 S('hilo-labio', 'TR4597755', '8673901', 'Labio superior con hilo', 6, 10, 'Cejas con hilo', 'Rápido, preciso y apto para pieles sensibles.', G+'C0w9J1ioxWU_01.webp'),
 S('hilo-labio-2', 'TR7560233', '14360542', 'Depilación facial con hilo · labio superior', 7, 5, 'Cejas con hilo', 'Retoque express de labio superior.', G+'C0w9J1ioxWU_01.webp'),
 S('hilo-menton', 'TR7560233', '14360541', 'Depilación facial con hilo · mentón', 8, 10, 'Cejas con hilo', 'Mentón limpio y suave, sin irritación.', G+'C0w9J1ioxWU_01.webp'),
 S('hilo-rostro', 'TR4597760', '8673906', 'Rostro completo con hilo', 35, 20, 'Cejas con hilo', 'Cejas, labio, mentón, patillas y frente: piel lisa y luminosa.', G+'C0w9J1ioxWU_03.webp'),
 S('hilo-hombre', 'TR6655521', '12643901', 'Cejas con hilo · hombre', 12, 20, 'Cejas con hilo', 'Limpieza natural, sin aspecto “depilado”.', G+'C0w9J1ioxWU_01.webp'),
 S('hilo-hombre-diseno', 'TR7560234', '14360543', 'Diseño de cejas con hilo · hombre', 15, 20, 'Cejas con hilo', 'Diseño masculino que ordena la mirada manteniendo el carácter.', G+'C0w9J1ioxWU_01.webp'),
 # Pestañas
 S('ext-clasicas', 'TR4597697', '8673824', 'Extensiones de pestañas clásicas (pelo a pelo)', 60, 120, 'Extensiones de pestañas', 'Una extensión sobre cada pestaña natural: efecto rímel elegante y ligero.', G+'C6WHyKstY1H_01.webp'),
 S('ext-2d3d', 'TR4597703', '8673830', 'Extensiones de pestañas 2D y 3D', 80, 120, 'Extensiones de pestañas', 'Abanicos de 2 o 3 fibras ultraligeras: más densidad sin perder naturalidad.', G+'DSH9mg9CO1a_01.webp'),
 S('ext-volumen', 'TR4597710', '8673839', 'Extensiones de pestañas volumen ruso', 80, 120, 'Extensiones de pestañas', 'Volumen superior y efecto más oscuro con fibras extrafinas personalizadas.', G+'DcyyMavjYhg_01.webp'),
 S('ext-mascara', 'TR6720525', '12769430', 'Extensiones efecto máscara', 60, 120, 'Extensiones de pestañas', 'Pestañas más largas, densas y definidas, como recién maquilladas.', G+'DQABuJxiD3T_01.webp'),
 S('ext-grupo', 'TR6659056', '12650435', 'Extensiones en grupo (punto a punto)', 40, 55, 'Extensiones de pestañas', 'Opción rápida para un evento: mirada de cine en menos de una hora.', G+'DQABuJxiD3T_02.webp'),
 S('ext-hilo', 'TP7362208', '13974500', 'Extensiones de pestañas + cejas con hilo', 100, 140, 'Extensiones de pestañas', 'La mirada completa en una sola cita.', G+'DSH9mg9CO1a_04.webp'),
 S('ext-retirada', 'TR4597746', '8673889', 'Retirada de extensiones', 15, 30, 'Extensiones de pestañas', 'Retirada profesional con removedor específico, sin tirones.', G+'C6WHyKstY1H_02.webp'),
 # Lifting
 S('lifting-coreano', 'TR4597723', '8673855', 'Lifting y tinte de pestañas · técnica coreana', 60, 55, 'Lifting de pestañas', 'Eleva, alarga e hidrata: como llevar máscara siempre puesta.', G+'DHGp1_uxMTg_01.webp'),
 S('lifting-tinte', 'TR7362217', '13974512', 'Lifting y tinte de pestañas', 50, 45, 'Lifting de pestañas', 'Curvatura y color para tus pestañas naturales.', G+'DHGp1_uxMTg_02.webp'),
 S('tinte-pestanas', 'TR7231627', '13732979', 'Tinte de pestañas', 10, 30, 'Lifting de pestañas', 'La elegancia del negro sin rímel.', G+'C6Em2DfNxdF_01.webp'),
 S('lifting-laminado', 'TP6655583', '12644034', 'Lifting de pestañas + laminado de cejas', 110, 95, 'Lifting de pestañas', 'El tándem que transforma la mirada sin extensiones.', G+'C8FjupStr5m_01.webp'),
 # Laminado y cejas
 S('laminado', 'TR4597727', '8673859', 'Laminado de cejas', 50, 40, 'Laminado y color de cejas', 'Cejas peinadas, alineadas y con más volumen durante semanas.', G+'DJzTvbyCeUR_02.webp'),
 S('henna', 'TR7231622', '13732967', 'Tinte de cejas con henna', 25, 30, 'Laminado y color de cejas', 'Define, rellena y fortalece el vello con propiedades naturales.', G+'DCCak8XNBTY_03.webp'),
 S('sombreado-temporal', 'TR4677559', '8837648', 'Sombreado temporal de cejas con diseño', 30, 45, 'Laminado y color de cejas', 'Diseño + depilación + tinte: el tratamiento más completo sin agujas.', G+'DCCak8XNBTY_01.webp'),
 # Micropigmentación
 S('micro-valoracion', 'TR6689744', '12708016', 'Valoración de micropigmentación (primera visita)', 30, 45, 'Micropigmentación', 'Diseño personalizado, prueba de alergia y técnica recomendada para ti.', G+'DfcXqdxCEo3_05.webp'),
 S('micro-polvo', 'TR4597689', '8673815', 'Micropigmentación de cejas efecto polvo (powder brows)', 250, 180, 'Micropigmentación', 'Acabado sombreado tipo maquillaje, degradado y muy natural.', G+'DfcXqdxCEo3_04.webp'),
 S('microblading', 'TR5074250', '9639968', 'Microblading de cejas', 150, 120, 'Micropigmentación', 'Trazos pelo a pelo que rellenan huecos y dan densidad.', G+'DAQn__ltK61_01.webp'),
 S('microblading-completo', 'TR5091141', '9673045', 'Microblading de cejas · sesión completa', 250, 180, 'Micropigmentación', 'Sesión extendida para diseños con más trabajo o correcciones.', G+'DAQn__ltK61_03.webp'),
 S('micro-retoque-mes', 'TR4597692', '8673819', 'Retoque de micropigmentación · al mes', 100, 60, 'Micropigmentación', 'Perfeccionamiento tras la cicatrización.', G+'Dd9knDKiL2q_05.webp'),
 S('micro-retoque-anual', 'TR4597692', '8673818', 'Retoque de micropigmentación · anual', 150, 60, 'Micropigmentación', 'Reaviva color y forma para mantener el resultado.', G+'Dd9knDKiL2q_06.webp'),
 S('micro-labios', 'TR4597690', '8673816', 'Micropigmentación de labios', 270, 120, 'Micropigmentación de labios', 'Color, contorno y frescura semipermanentes.', G+'DaxPvxLDSFN_02.webp'),
 S('labios-hidratacion', 'TR4677590', '8837710', 'Hidratación de labios con color (Dermapen + ácido hialurónico)', 40, 40, 'Micropigmentación de labios', 'Labios jugosos, suaves y con un toque de color, sin aumentar volumen.', G+'hl-labios_04.webp'),
 S('eyeliner', 'TR4597691', '8673817', 'Micropigmentación de ojos · eyeliner', 200, 120, 'Eyeliner permanente', 'Delineado fino que intensifica la mirada cada mañana.', G+'hl-labios_10.webp'),
 # Faciales
 S('limpieza', 'TR4597762', '8673908', 'Limpieza facial', 60, 60, 'Limpieza facial', 'Desmaquillado, exfoliación, vapor, extracción, sérum, mascarilla y masaje.', G+'DPlsD1liF8y_01.webp'),
 S('limpieza-profunda', 'TR7560217', '14360519', 'Limpieza facial profunda con cosmética coreana', 60, 60, 'Limpieza facial', 'Piel limpia, hidratada y radiante con fórmulas coreanas.', G+'DPlsD1liF8y_01.webp'),
 S('limpieza-dermapen', 'TP6658867', '12650493', 'Limpieza facial + Dermapen multivitamínico', 90, 115, 'Limpieza facial', 'Limpieza profunda + microagujas con cóctel de vitaminas A, C, E y B.', G+'DPlsD1liF8y_01.webp'),
 S('facial-hidratante', 'TR4677589', '8837709', 'Tratamiento facial hidratante y alta frecuencia', 70, 60, 'Tratamientos faciales', 'Hidratación profunda y alta frecuencia para una piel suave y nutrida.', G+'DPlsD1liF8y_01.webp'),
 S('facial-vitaminas', 'TR7560221', '14360523', 'Tratamiento facial cóctel de vitaminas', 65, 60, 'Tratamientos faciales', 'Luminosidad, suavidad y aspecto rejuvenecido.', G+'DPlsD1liF8y_01.webp'),
 S('facial-bbglow', 'TR7560220', '14360522', 'Tratamiento facial BB Glow', 99, 60, 'Tratamientos faciales', 'El tratamiento estrella coreano: tono uniforme y efecto “buena cara”.', G+'DPlsD1liF8y_01.webp'),
 S('facial-sensibles', 'TR7560222', '14360524', 'Tratamiento facial pieles sensibles', 65, 60, 'Tratamientos faciales', 'Calma rojeces, tirantez e irritación.', G+'DPlsD1liF8y_01.webp'),
 S('facial-grasas', 'TR7560218', '14360520', 'Tratamiento facial pieles grasas', 65, 60, 'Tratamientos faciales', 'Equilibra el sebo y unifica el tono.', G+'DPlsD1liF8y_01.webp'),
 S('facial-exfoliante', 'TR7560223', '14360525', 'Tratamiento facial exfoliante', 45, 60, 'Tratamientos faciales', 'Renovación celular para una textura fina y uniforme.', G+'DPlsD1liF8y_01.webp'),
 S('facial-drenaje', 'TR7560219', '14360521', 'Drenaje linfático facial', 45, 60, 'Tratamientos faciales', 'Movimientos suaves que deshinchan y descongestionan.', G+'DPlsD1liF8y_01.webp'),
 S('facial-masaje', 'TR6712556', '12753438', 'Masaje facial reafirmante', 45, 45, 'Tratamientos faciales', 'Firmeza, circulación y relajación muscular.', G+'DPlsD1liF8y_01.webp'),
 S('facial-completo', 'TR6658866', '12649973', 'Tratamiento facial completo (115 min)', 90, 115, 'Tratamientos faciales', 'Protocolo extendido y personalizado según el diagnóstico de tu piel.', G+'DPlsD1liF8y_01.webp'),
 # Maquillaje
 S('maq-dia', 'TR5074242', '9639956', 'Maquillaje de día', 40, 45, 'Maquillaje', 'Natural y luminoso. Incluye ampolla de larga duración.', 'assets/video/jen-marca.jpg'),
 S('maq-evento', 'TR5074242', '9639957', 'Maquillaje para evento', 50, 45, 'Maquillaje', 'Bodas, bautizos, cenas y sesiones de fotos.', 'assets/video/jen-marca.jpg'),
 S('maq-noche', 'TR5074242', '9639955', 'Maquillaje de noche', 60, 45, 'Maquillaje', 'Más intensidad y fijación para brillar hasta el final.', 'assets/video/jen-marca.jpg'),
]
POR_K = {s['k']: s for s in CARTA}
