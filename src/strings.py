# -*- coding: utf-8 -*-
# Site copy, EN and LT. Figures: AD27 "ALPINK" flyer (Nov 2026), Company overview EN V2 (2026-11-04),
# Investor deck EN (2026-11-12), Strategic investment overview (2026-11-06), Binom 1 presentation (2025-12-07).

MAIL = "avmpilot@gmail.com"
PHONE = "+370 665 17 573"
PHONE_HREF = "+37066517573"
FB = "https://www.facebook.com/profile.php?id=61565368421510"
CODE = "303584855"

EN = dict(
    lang="en", other_lang="lt", other_href="lt/", other_label="LT", self_label="EN", root="",
    title="Aeromagija — aviation systems and technology, Lithuania",
    description="Aeromagija (UAB Budivnika) develops aviation systems and technology in Lithuania: the AD-27 universal unmanned platform, the Binom1 hybrid aircraft for 3D mobility and the NERINGA flight controller.",
    skip="Skip to content",
    nav_ad27="AD-27", nav_binom="Binom1", nav_neringa="NERINGA", nav_bureau="Experience", nav_contact="Contact",
    nav_label="Main", lang_label="Language",

    h1="We develop aviation systems that make 3D mobility real.",
    lede="At Aeromagija, we design, assemble and flight-test our own aircraft at our manufacturing site near Vilnius, and we develop the flight software in-house. Our AD-27 UAV is already operational and is currently undergoing a flight-testing programme. Next to come is Binom1, our single-seat aircraft, together with NERINGA, our proprietary flight controller. Between them, they will bring safe private flying into everyday life.",
    cta="Contact", cta2="See how it works",
    mail_subject="Aeromagija — enquiry", deck_subject="Aeromagija — request for the investor deck",
    video_cap="AD-27 catapult launch · Valkininkai airfield, Lithuania",
    video_label="Video: AD-27 launched from its mechanical catapult and climbing away over a grass airfield",

    chain_h="The whole chain in one team",
    ch1h="Aerodynamics & design", ch1p="Configuration, loads, performance.",
    ch2h="Airframe & tooling", ch2p="Composite airframes and moulds, built in-house.",
    ch3h="Flight testing", ch3p="The founder is the test pilot.",
    ch4h="Flight control", ch4p="NERINGA, our own autopilot.",
    ch5h="Ground station", ch5p="Houston, our own control software.",

    a_tag="AD-27 “ALPINK”", a_status="Flight testing",
    a_h="One universal unmanned platform, and the test bed for NERINGA.",
    a_p="A long-endurance fixed-wing aircraft for large areas. It launches from a mechanical catapult or from wheels, with no runway, fuel station or external power. Several engine and wing configurations adapt it to the task. AD-27 is also our proof that we can take an aircraft from drawing to flight.",
    a_photo_alt="AD-27 on the grass at Valkininkai airfield with the Lithuanian flag behind it",
    a_photo_cap="AD-27 at the test field · Valkininkai airfield",
    a_spec_h="Monitor configuration",
    a_k1="Take-off mass", a_v1="32 kg",
    a_k2="Payload", a_v2="3–12.5 kg",
    a_k3="Cruise / max speed", a_v3="88 / 115 km/h",
    a_k4="Endurance", a_v4="up to 12 h 45 min",
    a_k5="Range", a_v5="1,120 km",
    a_k6="Operating radius", a_v6="530 km",
    a_k7="Fuel", a_v7="3.0–15.3 l (A95)",
    a_k8="Launch", a_v8="catapult or wheels",
    a_proof="21 successful test flights in 2026, the longest 45 minutes. Endurance and range are calculated, not yet flown.",
    a_uses_h="Where it works",
    u1h="Forests & wildfire", u1p="Large-area monitoring, early fire detection, support for firefighting.",
    u2h="Agriculture & land", u2p="Field monitoring and large-area aerial survey.",
    u3h="Energy & utilities", u3p="Power lines, pipelines, wind and solar parks.",
    u4h="Transport & infrastructure", u4p="Railways, roads, bridges, ports: regular inspection and mapping.",
    u5h="Search & rescue", u5p="Flood and disaster assessment, search over large areas.",
    u6h="Relay & delivery", u6p="Airborne telecom relay; urgent parts and medical supplies to remote sites.",
    a_scan_h="Ground covered in one 8-hour flight",
    a_scan_note="Estimate at 90 km/h, 60° camera field of view, 20% for turns and overlap, no wind.",
    a_scan_alt="Height above ground",
    strip_h="From the field log",
    st1_alt="AD-27 on its catapult at Valkininkai, crew at work beside the car", st1_cap="Catapult set-up",
    st2_alt="Two engineers preparing AD-27 on the grass under a clear sky", st2_cap="Pre-flight checks",
    st3_alt="AD-27 beside the launch catapult at dusk", st3_cap="Dusk session",
    st4_alt="Wide view of the test field with two airframes, vans and crew", st4_cap="Test day, Valkininkai",

    b_tag="Binom1", b_status="Tooling in production",
    b_h="A hybrid aircraft that makes 3D mobility real.",
    b_p="Not an eVTOL and not a toy: a wing, proven aviation solutions and one new idea. Two electric motors ahead of the wing blow air over it for take-off and landing, then fold their propellers away in cruise. A lawn-sized strip is enough, a second independent power system is always on board, and the aircraft flies between cities on the main engine.",
    b_climb_alt="Binom1 CAD model: white airframe, nose propeller, short canard with two electric pusher motors on its tips, orange main gear legs",
    b_climb_cap="Binom1 · design model",
    b_flap_alt="Engineering drawing of the Binom1 slotted flap deflected 35 degrees", b_flap_cap="Slotted flap, 35°",
    b_flow_alt="Computed streamlines over the Binom1 fuselage and wing", b_flow_cap="Computed streamlines",
    b_i1h="Blown wing", b_i1p="Lift coefficient 3.5–4.2 instead of 1.2: lift-off at 52 km/h, stall at 45 km/h, ground roll 36 m.",
    b_i2h="Second power system", b_i2p="If the main engine stops, about 10 km of level flight on the electric motors instead of 2.4 km of gliding.",
    b_i3h="Parking space, not a hangar", b_i3p="Quick-detachable wing: the aircraft fits a car parking space or a trailer box.",
    b_i4h="With NERINGA on board", b_i4p="Autonomy and a wider weather window today; in perspective, fully automatic flight from strip to strip.",
    b_k1="Take-off mass", b_v1="250–280 kg",
    b_k2="Cruise / max", b_v2="170 / 220 km/h",
    b_k3="Range", b_v3="≈ 600 km · 5 h",
    b_k4="Take-off and landing", b_v4="40–60 m",
    b_k5="Cabin width", b_v5="1.1 m",
    b_k6="UAV version", b_v6="100 kg · ≈ 5 h",
    b_note="Calculated figures; UAV figures are estimates.",

    f_h="Home 120 km away. Office in one hour.",
    f_p="Our cities are the roadsides of the car era: people accept about 45 minutes to reach work. By car that means living 20–40 km out. Binom1 covers about 120 km in the same time and lands at the city's edge.",
    f_alt="Film: Justina walks from her house in a cottage village to Binom1 on the grass strip, takes off, works on her laptop in cruise, lands at an airpark on the city edge, takes the metro and walks into her office in under an hour.",
    st1=[("120 km","from home"),("170 km/h","cruise"),("40–60 m","take-off run"),("< 1 h","door to office")],
    st2=[("110 km","airpark to Vilnius"),("45 min","in the air"),("1 km","by e-scooter")],
    cgi="CGI",
    d_h="What it changes around a city",
    d1v="9–16×", d1p="more area within 45 minutes of the centre",
    d2v="3–5×", d2p="lower home prices in an airpark than in a big-city centre",
    d3v="100–150 m", d3p="grass strip, part of the community like a playground or a cycle path",

    n_tag="NERINGA · Houston", n_status="Low-level layer complete",
    n_h="A new-generation three-level flight controller.",
    n_p="NERINGA combines proven control algorithms with an AI agent that advises the pilot, helps the pilot or takes over altogether. It flies take-off, the mission, the return and the landing on STM32 boards; Houston is the ground station that talks to it. Both are Lithuanian end-to-end development, written in our team.",
    n_vid_label="Video: onboard camera of AD-27 during an automatic return, banking over fields",
    n_vid_cap="Onboard camera, AD-27 · automatic return (RTL), about 6 km from home",
    h_vid_label="Screen recording: Houston ground station during a simulated flight, with attitude display, map and on-board messages",
    h_vid_cap="Houston ground station · recorded simulator flight, time-lapse",
    n_stage_h="What the AI agent does",
    n_s1h="Advises", n_s1p="Keeps the full picture and prompts the pilot.",
    n_s2h="Helps", n_s2p="Takes over the hardest phases: approach, flare, touchdown.",
    n_s3h="Replaces", n_s3p="Flies the whole flight; the pilot supervises or works.",
    n_now="Low-level layer complete, November 2026. First flight with NERINGA on board: December 2026 – January 2027.",

    e_h="Experience: from XiAT-650 to today",
    e_p="Each aircraft taught us something the next one uses.",
    e1y="2012", e1n="XiAT-650", e1p="Very light agricultural aircraft, JAR-VLA class, up to 750 kg: fertilising, crop protection, fire patrol.",
    e1_alt="White XiAT-650 high-wing aircraft on a grass airfield at sunset",
    e2y="2018", e2n="City Fly", e2p="Personal aircraft; prototype built in our own workshop: fuselage, wing, landing gear.",
    e2_alt="City Fly prototype in the workshop: composite fuselage, wing structure and landing gear assembled",
    e3y="2024", e3n="AD-27", e3p="Universal unmanned platform; flight testing since 2025.",
    e3_alt="AD-27 unmanned aircraft on a grass airfield before a test flight",
    e4y="2025", e4n="Binom1", e4p="Hybrid aircraft for 3D mobility; tooling in production.",
    e4_alt="Binom1 visualisation: white aircraft parked on a grass strip at sunrise, canard with electric pods",
    e5y="2026", e5n="NERINGA · Houston", e5p="Own flight controller and ground station.",
    log_h="Other projects from the archive",

    t_h="One full-cycle team, from wing to code",
    t_p="Aerodynamics, flight testing, certification, the autopilot and production in one small team and our own 777 m² workshop near Vilnius.",
    t1n="Alexander Murakhovsky", t1r="Founder & CEO",
    t1p="Military pilot and aviation engineer: 25 years in aviation, 30 in business. Designs and flight-tests the aircraft himself.",
    t2n="Dmytro Zinchenko, PhD", t2r="Aerodynamics & certification",
    t2p="30+ years at Antonov; VilniusTech. Knows how to take an aircraft to certification.",
    t3n="Oleg Bourdo", t3r="Systems & software",
    t3p="20+ years in embedded systems and robotics, 5 years in AI. Writes NERINGA.", w_cap="The workshop near Vilnius",
    w_alt3="Red AD-27 airframe with a carbon nose cone on a workshop stand",

    c_h="Work with us",
    c1h="Pilot project", c1p="One task, one operator, a measurable result in a controlled demonstration.",
    c2h="Aerial data as a service", c2p="We fly the mission, you receive the data.",
    c3h="Platform & integration", c3p="An aircraft configured with your payload, ground station and training.",
    c4h="R&D partnership", c4p="Joint development, grants, testing of new sensors and missions.",
    i_visit="You are welcome to visit our workshop near Vilnius.", i_deck="Request the pitch deck", i_call="Call",

    v_h="Why a wing, not an eVTOL",
    v1h="Urban eVTOL", v1p="About 20 minutes of flight, while aviation rules keep about 15 minutes as a reserve. Hovering needs thrust of about 1.5× the weight.",
    v2h="Binom1", v2p="Up to 5 hours of flight. From about 60 km/h the wing carries the aircraft; thrust only has to overcome drag, a fifth to a quarter of the weight.",
    n_sense_h="Why autonomy widens the weather window",
    n_sense_p="A car drives in fog, rain and low cloud; a small aircraft does not. NERINGA is built to see for itself.",
    n_se1h="Cameras", n_se1p="Ground, obstacles, horizon, other aircraft.",
    n_se2h="Terrain-following radar", n_se2p="The same, in fog and cloud.",
    n_se3h="Magnetic navigation", n_se3p="A rough position from the Earth's magnetic field, so visual navigation matches images only within that area, not the whole map. Published industry flight tests of magnetic navigation have shown accuracy within 550 m 64% of the time, and within 3.7 km at all times.",
    n_goal="The goal: you sit in the aircraft and work on a client presentation while it flies itself.",
    i_pitch="Investors: the pitch deck, business plan and financial model are available on request.",
    v_alt="Film: a modern airpark village with a grass runway in the middle; a pilot walks to his Binom1 by the hangar and takes off; a map shows 25, 50 and 100 km rings around Vilnius and a 45-minute flight from the airpark 110 km out, while a car covers about a third of the way; Binom1 approaches along the Neris and the trip ends by e-scooter.",
    faq_h="Questions and answers",
    faq=[
     ("What is Binom1?","A single-seat hybrid light aircraft from Lithuania for everyday personal air travel. A petrol engine drives the nose propeller; two electric motors on a short front wing blow air over the main wing for take-off and landing, then fold their propellers away in cruise."),
     ("How much runway does Binom1 need?","About 40–60 m for take-off and landing: a mown grass strip of 100–150 m, the size of a village lawn, is enough. Stall speed is 45 km/h."),
     ("How fast and how far does it fly?","Cruise 170 km/h, maximum 220 km/h, range about 600 km or 5 hours (calculated). From an airpark 110 km out, Vilnius is about 45 minutes away."),
     ("Why a wing and not an eVTOL?","An urban eVTOL flies about 20 minutes, and aviation rules keep about 15 minutes in reserve. Binom1 flies up to 5 hours because the wing carries it; thrust only has to overcome drag."),
     ("What happens if the engine stops?","The electric motors are a second, independent power system: about 10 km of level flight instead of 2.4 km of gliding."),
     ("What is NERINGA?","Our own three-level flight controller: control algorithms plus an AI agent that advises the pilot, helps in the hardest phases or flies the whole flight. It is tested on the AD-27 UAV; Houston is its ground station."),
     ("What is AD-27 used for?","Long-endurance monitoring of forests and wildfire, agriculture, power lines, railways and search and rescue. It launches from a catapult or from wheels; 21 test flights in 2026."),
     ("When can I fly one, and can I invest?","Binom1 tooling is in production and the prototype is the next step. For partnerships, pilot projects or the investor deck, write to avmpilot@gmail.com."),
    ], f_copy="© 2026 UAB Budivnika",
)

LT = dict(
    lang="lt", other_lang="en", other_href="../", other_label="EN", self_label="LT", root="../",
    title="Aeromagija — aviacijos sistemos ir technologijos, Lietuva",
    description="Aeromagija (UAB Budivnika) Lietuvoje kuria aviacijos sistemas ir technologijas: universalią bepilotę platformą AD-27, hibridinį lėktuvą Binom1 3D mobilumui ir skrydžio valdiklį NERINGA.",
    skip="Pereiti prie turinio",
    nav_ad27="AD-27", nav_binom="Binom1", nav_neringa="NERINGA", nav_bureau="Patirtis", nav_contact="Kontaktai",
    nav_label="Pagrindinis meniu", lang_label="Kalba",

    h1="Kuriame aviacijos sistemas, kurios 3D mobilumą paverčia realybe.",
    lede="Aeromagija pati projektuoja, surenka ir ore bando savo orlaivius savo gamybinėje bazėje prie Vilniaus, o skrydžio programinę įrangą kuria pati. Mūsų bepilotis AD-27 jau veikia ir šiuo metu vykdoma jo skrydžių bandymų programa. Toliau – vienvietis lėktuvas Binom1 kartu su mūsų nuosavu skrydžio valdikliu NERINGA. Kartu jie atneš saugius asmeninius skrydžius į kasdienį gyvenimą.",
    cta="Susisiekti", cta2="Kaip tai veikia",
    mail_subject="Aeromagija — užklausa", deck_subject="Aeromagija — investuotojų pristatymo užklausa",
    video_cap="AD-27 paleidimas katapulta · Valkininkų aerodromas, Lietuva",
    video_label="Vaizdo įrašas: AD-27 paleidžiamas mechanine katapulta ir kyla virš žolinio aerodromo",

    chain_h="Visa grandinė vienoje komandoje",
    ch1h="Aerodinamika ir projektavimas", ch1p="Konfigūracija, apkrovos, charakteristikos.",
    ch2h="Sklandmuo ir įranga", ch2p="Kompozitiniai sklandmenys ir formos, gaminami patys.",
    ch3h="Skrydžių bandymai", ch3p="Įkūrėjas – bandytojas pilotas.",
    ch4h="Skrydžio valdymas", ch4p="NERINGA – mūsų autopilotas.",
    ch5h="Antžeminė stotis", ch5p="Houston – mūsų valdymo programa.",

    a_tag="AD-27 „ALPINK“", a_status="Skrydžių bandymai",
    a_h="Viena universali bepilotė platforma ir NERINGA bandymų stendas.",
    a_p="Ilgai skrendantis fiksuoto sparno orlaivis dideliems plotams. Paleidžiamas mechanine katapulta arba nuo ratų – be kilimo tako, degalinės ir išorinio maitinimo. Keli variklio ir sparno variantai pritaiko jį užduočiai. AD-27 – ir mūsų įrodymas, kad orlaivį mokame atvesti nuo brėžinio iki skrydžio.",
    a_photo_alt="AD-27 ant žolės Valkininkų aerodrome, už jo – Lietuvos vėliava",
    a_photo_cap="AD-27 bandymų lauke · Valkininkų aerodromas",
    a_spec_h="Stebėjimo konfigūracija",
    a_k1="Kilimo masė", a_v1="32 kg",
    a_k2="Naudingoji apkrova", a_v2="3–12,5 kg",
    a_k3="Kreiserinis / didž. greitis", a_v3="88 / 115 km/h",
    a_k4="Skrydžio trukmė", a_v4="iki 12 h 45 min",
    a_k5="Nuotolis", a_v5="1 120 km",
    a_k6="Veikimo spindulys", a_v6="530 km",
    a_k7="Degalai", a_v7="3,0–15,3 l (A95)",
    a_k8="Paleidimas", a_v8="katapulta arba ratai",
    a_proof="2026 m. – 21 sėkmingas bandomasis skrydis, ilgiausias – 45 minutės. Trukmė ir nuotolis apskaičiuoti, dar neišskraidyti.",
    a_uses_h="Kur jis dirba",
    u1h="Miškai ir gaisrai", u1p="Didelių plotų stebėsena, ankstyvas gaisrų aptikimas, pagalba gesinant.",
    u2h="Žemės ūkis", u2p="Laukų stebėsena ir didelių plotų aerofotografija.",
    u3h="Energetika", u3p="Elektros linijos, vamzdynai, vėjo ir saulės parkai.",
    u4h="Transportas ir infrastruktūra", u4p="Geležinkeliai, keliai, tiltai, uostai: reguliari apžiūra ir kartografavimas.",
    u5h="Paieška ir gelbėjimas", u5p="Potvynių ir nelaimių vertinimas, paieška dideliuose plotuose.",
    u6h="Retransliacija ir pristatymas", u6p="Ryšio retransliacija ore; skubios dalys ir vaistai į atokias vietas.",
    a_scan_h="Plotas, apžvelgiamas per vieną 8 valandų skrydį",
    a_scan_note="Įvertis esant 90 km/h, 60° kameros matymo laukui, 20 % posūkiams ir persidengimui, be vėjo.",
    a_scan_alt="Aukštis virš žemės",
    strip_h="Iš bandymų žurnalo",
    st1_alt="AD-27 ant katapultos Valkininkuose, komanda dirba prie automobilio", st1_cap="Katapultos paruošimas",
    st2_alt="Du inžinieriai ruošia AD-27 ant žolės giedrą dieną", st2_cap="Patikra prieš skrydį",
    st3_alt="AD-27 prie paleidimo katapultos sutemus", st3_cap="Vakaro sesija",
    st4_alt="Bandymų lauko vaizdas su dviem sklandmenimis, furgonais ir komanda", st4_cap="Bandymų diena, Valkininkai",

    b_tag="Binom1", b_status="Gaminama įranga",
    b_h="Hibridinis lėktuvas, kuris 3D mobilumą paverčia realybe.",
    b_p="Ne eVTOL ir ne žaislas: sparnas, patikrinti aviacijos sprendimai ir viena nauja idėja. Du elektros varikliai prieš sparną kilimo ir tūpimo metu pučia orą per jį, o kreiseriniame skrydyje jų sraigtai susiskleidžia. Pakanka vejos dydžio juostos, borte visada yra antra nepriklausoma jėgainė, o tarp miestų lėktuvas skrenda pagrindiniu varikliu.",
    b_climb_alt="Binom1 CAD modelis: baltas sklandmuo, priekinis propeleris, trumpas priekinis sparnelis su dviem elektriniais stumiančiais varikliais galuose, oranžinės pagrindinės važiuoklės kojos",
    b_climb_cap="Binom1 · projektinis modelis",
    b_flap_alt="Binom1 plyšinio užsparnio, atlenkto 35 laipsnius, inžinerinis brėžinys", b_flap_cap="Plyšinis užsparnis, 35°",
    b_flow_alt="Apskaičiuotos srovės linijos aplink Binom1 fiuzeliažą ir sparną", b_flow_cap="Apskaičiuotos srovės linijos",
    b_i1h="Pučiamas sparnas", b_i1p="Keliamosios jėgos koeficientas 3,5–4,2 vietoj 1,2: atsiplėšimas 52 km/h, smuka 45 km/h, įsibėgėjimas 36 m.",
    b_i2h="Antra jėgainė", b_i2p="Sustojus pagrindiniam varikliui – apie 10 km horizontalaus skrydžio elektros varikliais vietoj 2,4 km sklandymo.",
    b_i3h="Stovėjimo vieta, ne angaras", b_i3p="Greitai nuimamas sparnas: lėktuvas telpa į automobilio stovėjimo vietą ar priekabos dėžę.",
    b_i4h="Su NERINGA borte", b_i4p="Autonomija ir platesnis oro sąlygų langas jau dabar; ateityje – visiškai automatinis skrydis nuo juostos iki juostos.",
    b_k1="Kilimo masė", b_v1="250–280 kg",
    b_k2="Kreiserinis / didž.", b_v2="170 / 220 km/h",
    b_k3="Nuotolis", b_v3="≈ 600 km · 5 h",
    b_k4="Kilimas ir tūpimas", b_v4="40–60 m",
    b_k5="Kabinos plotis", b_v5="1,1 m",
    b_k6="Bepilotė versija", b_v6="100 kg · ≈ 5 h",
    b_note="Apskaičiuoti duomenys; bepilotės versijos duomenys – įverčiai.",

    f_h="Namai už 120 km. Biure – per valandą.",
    f_p="Mūsų miestai – automobilių eros pakelės: iki darbo žmonės sutinka važiuoti apie 45 minutes. Automobiliu tai reiškia gyventi už 20–40 km. Binom1 per tą patį laiką įveikia apie 120 km ir nusileidžia miesto pakraštyje.",
    f_alt="Filmas: Justina iš namų kotedžų kvartale eina prie Binom1 ant žolės juostos, pakyla, kreiserinio skrydžio metu dirba su nešiojamuoju kompiuteriu, nusileidžia aeroparke miesto pakraštyje, važiuoja metro ir per mažiau nei valandą įeina į biurą.",
    st1=[("120 km","nuo namų"),("170 km/h","kreiserinis"),("40–60 m","įsibėgėjimas"),("< 1 val.","iki biuro")],
    st2=[("110 km","nuo aeroparko iki Vilniaus"),("45 min","ore"),("1 km","paspirtuku")],
    cgi="CGI",
    d_h="Ką tai keičia aplink miestą",
    d1v="9–16×", d1p="daugiau ploto per 45 minutes nuo centro",
    d2v="3–5×", d2p="pigesni namai aeroparke nei didmiesčio centre",
    d3v="100–150 m", d3p="žolės juosta – bendruomenės dalis, kaip žaidimų aikštelė ar dviračių takas",

    n_tag="NERINGA · Houston", n_status="Žemesnysis lygis baigtas",
    n_h="Naujos kartos trijų lygių skrydžio valdiklis.",
    n_p="NERINGA jungia patikrintus valdymo algoritmus ir DI agentą, kuris pilotui pataria, padeda arba visiškai jį pakeičia. STM32 plokštėse jis atlieka kilimą, misiją, grįžimą ir tūpimą; Houston – su juo bendraujanti antžeminė stotis. Abu – lietuviškas viso ciklo kūrinys, parašytas mūsų komandoje.",
    n_vid_label="Vaizdo įrašas: AD-27 borto kamera automatinio grįžimo metu, posūkis virš laukų",
    n_vid_cap="AD-27 borto kamera · automatinis grįžimas (RTL), apie 6 km nuo namų",
    h_vid_label="Ekrano įrašas: antžeminė stotis Houston imituoto skrydžio metu – padėties indikatorius, žemėlapis ir borto pranešimai",
    h_vid_cap="Antžeminė stotis Houston · įrašytas simuliatoriaus skrydis, pagreitinta",
    n_stage_h="Ką daro DI agentas",
    n_s1h="Pataria", n_s1p="Mato visą vaizdą ir pasufleruoja pilotui.",
    n_s2h="Padeda", n_s2p="Perima sunkiausias fazes: artėjimą, išlyginimą, nutūpimą.",
    n_s3h="Pakeičia", n_s3p="Atlieka visą skrydį; pilotas prižiūri arba dirba.",
    n_now="Žemesnysis lygis baigtas 2026 m. lapkritį. Pirmasis skrydis su NERINGA borte: 2026 m. gruodis – 2027 m. sausis.",

    e_h="Patirtis: nuo XiAT-650 iki šiandien",
    e_p="Kiekvienas orlaivis išmokė to, ką naudoja kitas.",
    e1y="2012", e1n="XiAT-650", e1p="Labai lengvas žemės ūkio lėktuvas, JAR-VLA klasė, iki 750 kg: tręšimas, augalų apsauga, gaisrų patruliavimas.",
    e1_alt="Baltas aukštasparnis XiAT-650 ant žolės aerodromo saulėlydžio metu",
    e2y="2018", e2n="City Fly", e2p="Asmeninis lėktuvas; prototipas surinktas savo dirbtuvėse: fiuzeliažas, sparnas, važiuoklė.",
    e2_alt="City Fly prototipas dirbtuvėse: surinktas kompozitinis fiuzeliažas, sparno konstrukcija ir važiuoklė",
    e3y="2024", e3n="AD-27", e3p="Universali bepilotė platforma; skrydžių bandymai nuo 2025 m.",
    e3_alt="Bepilotis AD-27 ant žolės aerodromo prieš bandomąjį skrydį",
    e4y="2025", e4n="Binom1", e4p="Hibridinis lėktuvas 3D mobilumui; gaminama įranga.",
    e4_alt="Binom1 vizualizacija: baltas lėktuvas ant žolės juostos saulėtekio metu, priekinis sparnelis su elektrinėmis gondolomis",
    e5y="2026", e5n="NERINGA · Houston", e5p="Savas skrydžio valdiklis ir antžeminė stotis.",
    log_h="Kiti archyvo projektai",

    t_h="Viso ciklo komanda – nuo sparno iki kodo",
    t_p="Aerodinamika, skrydžių bandymai, sertifikavimas, autopilotas ir gamyba – vienoje nedidelėje komandoje ir mūsų 777 m² dirbtuvėse prie Vilniaus.",
    t1n="Aleksandr Murachovskij", t1r="Įkūrėjas ir generalinis direktorius",
    t1p="Karo lakūnas ir aviacijos inžinierius: 25 metai aviacijoje, 30 – versle. Pats projektuoja ir bando orlaivius ore.",
    t2n="Dmytro Zinčenko, dr.", t2r="Aerodinamika ir sertifikavimas",
    t2p="Daugiau nei 30 metų „Antonov“; VilniusTech. Žino, kaip orlaivį atvesti iki sertifikavimo.",
    t3n="Oleg Bourdo", t3r="Sistemos ir programinė įranga",
    t3p="Daugiau nei 20 metų įterptinėse sistemose ir robotikoje, 5 metai DI srityje. Rašo NERINGA.", w_cap="Dirbtuvės prie Vilniaus",
    w_alt3="Raudonas AD-27 sklandmuo su anglies pluošto nosimi ant stovo dirbtuvėse",

    c_h="Dirbkime kartu",
    c1h="Bandomasis projektas", c1p="Viena užduotis, vienas operatorius, išmatuojamas rezultatas kontroliuojamoje demonstracijoje.",
    c2h="Aerodata kaip paslauga", c2p="Mes skrendame, jūs gaunate duomenis.",
    c3h="Platforma ir integracija", c3p="Orlaivis su jūsų įranga, antžemine stotimi ir mokymu.",
    c4h="MTEP partnerystė", c4p="Bendras kūrimas, dotacijos, naujų jutiklių ir misijų bandymai.",
    i_visit="Kviečiame apsilankyti mūsų dirbtuvėse prie Vilniaus.", i_deck="Paprašyti pristatymo", i_call="Skambinti",

    v_h="Kodėl sparnas, o ne eVTOL",
    v1h="Miesto eVTOL", v1p="Apie 20 minučių skrydžio, kai aviacijos taisyklės apie 15 minučių laiko atsargai. Kabant reikia traukos, maždaug 1,5 karto didesnės už svorį.",
    v2h="Binom1", v2p="Iki 5 valandų skrydžio. Nuo maždaug 60 km/h lėktuvą laiko sparnas; trauka tik įveikia pasipriešinimą – nuo penktadalio iki ketvirtadalio svorio.",
    n_sense_h="Kodėl autonomija praplečia oro sąlygų langą",
    n_sense_p="Automobilis važiuoja rūke, lietuje ir esant žemiems debesims; mažas lėktuvas – ne. NERINGA kuriama matyti pati.",
    n_se1h="Kameros", n_se1p="Žemė, kliūtys, horizontas, kiti orlaiviai.",
    n_se2h="Reljefo sekimo radaras", n_se2p="Tas pat – rūke ir debesyse.",
    n_se3h="Magnetinė navigacija", n_se3p="Apytikslė padėtis pagal Žemės magnetinį lauką, kad vaizdinė navigacija lygintų vaizdus tik toje zonoje, o ne visame žemėlapyje. Paskelbti aviacijos pramonės magnetinės navigacijos skrydžių bandymai parodė tikslumą iki 550 m 64 % laiko ir iki 3,7 km – visą laiką.",
    n_goal="Tikslas: sėdite lėktuve ir ruošiate pristatymą klientui, o jis skrenda pats.",
    i_pitch="Investuotojams: pristatymą, verslo planą ir finansinį modelį pateikiame paprašius.",
    v_alt="Filmas: modernus aeroparko kvartalas su žolės pakilimo taku viduryje; pilotas eina prie savo Binom1 prie angaro ir pakyla; žemėlapyje – 25, 50 ir 100 km spinduliai aplink Vilnių ir 45 minučių skrydis iš aeroparko už 110 km, o automobilis per tą laiką įveikia apie trečdalį kelio; Binom1 artėja palei Nerį, o kelionė baigiama paspirtuku.",
    faq_h="Klausimai ir atsakymai",
    faq=[
     ("Kas yra Binom1?","Vienvietis hibridinis lengvasis lėktuvas iš Lietuvos kasdienėms asmeninėms kelionėms oru. Benzininis variklis suka priekinį propelerį; du elektriniai varikliai ant trumpo priekinio sparnelio pučia orą per pagrindinį sparną kylant ir tupiant, o kreiseriniame skrydyje jų propeleriai susilanksto."),
     ("Kokio ilgio juostos reikia Binom1?","Apie 40–60 m kilti ir tūpti: pakanka 100–150 m nušienautos žolės juostos, kaip kaimo pievelės. Smukos greitis – 45 km/h."),
     ("Kaip greitai ir kaip toli jis skrenda?","Kreiserinis greitis 170 km/h, didžiausias 220 km/h, nuotolis apie 600 km arba 5 valandos (apskaičiuota). Iš aeroparko už 110 km iki Vilniaus – apie 45 minutės."),
     ("Kodėl sparnas, o ne eVTOL?","Miesto eVTOL skrenda apie 20 minučių, o aviacijos taisyklės reikalauja apie 15 minučių atsargos. Binom1 skrenda iki 5 valandų, nes jį neša sparnas; trauka turi įveikti tik pasipriešinimą."),
     ("Kas nutinka, jei variklis sustoja?","Elektriniai varikliai – antra nepriklausoma jėgainė: apie 10 km horizontalaus skrydžio vietoj 2,4 km sklandymo."),
     ("Kas yra NERINGA?","Mūsų trijų lygių skrydžio valdiklis: valdymo algoritmai ir DI agentas, kuris pataria pilotui, padeda sunkiausiose fazėse arba skrenda visą skrydį. Bandomas su bepiločiu AD-27; Houston – jo antžeminė stotis."),
     ("Kam naudojamas AD-27?","Ilgos trukmės miškų ir gaisrų, žemės ūkio, elektros linijų, geležinkelių stebėjimui, paieškai ir gelbėjimui. Kyla iš katapultos arba ant ratų; 2026 m. – 21 bandomasis skrydis."),
     ("Kada galėsiu skristi ir ar galiu investuoti?","Binom1 įrankiai gaminami, kitas žingsnis – prototipas. Dėl partnerystės, bandomųjų projektų ar investuotojo pristatymo rašykite avmpilot@gmail.com."),
    ], f_copy="© 2026 UAB Budivnika",
)

LOG = [("2015", "Aurora 50"), ("2018", "Bi-Copter LitMicro"), ("2020", "CFLY"), ("2023", "D7 round wing"),
       ("2024", "Eklips 40"), ("2024", "City Fly 5"), ("2026", "AD-15 Walker"), ("2026", "Binom Omega")]
LOG_LT = {"D7 round wing": "D7 apvalus sparnas"}

SCAN = [("200 m", "133 km²"), ("500 m", "333 km²"), ("1,000 m", "665 km²")]
SCAN_LT = [("200 m", "133 km²"), ("500 m", "333 km²"), ("1 000 m", "665 km²")]

CITIES = {"en": ["Vilnius", "London", "San Francisco"], "lt": ["Vilnius", "Londonas", "San Franciskas"]}

# ---------------------------------------------------------------------------
# V2 (13.12.2026): premium scroll layout from the design study.
# Site rules (Alexander): no dates or deadlines; "weight", never "mass";
# no "UAB Budivnika" on the site (write "Aeromagija™"); never say NERINGA has flown;
# no round amount in the investor line.
# ---------------------------------------------------------------------------
EN.update(
    description="Aeromagija develops aviation systems in Lithuania: the Binom1 hybrid short take-off aircraft for everyday air mobility, the NERINGA flight controller and the AD-27 long-endurance UAV.",
    f_copy="© 2026 Aeromagija™ · Vilnius, Lithuania",
    nav_team="Team",
    cgi_v="Visualisation (CGI)", scroll="Scroll", loading="Loading film",
    bo_h="Binom1", bo_p="A hybrid short take-off aircraft for everyday air mobility.",
    lead_h="Home 110 km out. Office in under an hour.",
    lead_p="By car, 45 minutes means living 20–40 km from the city. Binom1 covers about 110 km in the same time and lands on a grass strip at the city's edge.",
    vil_alt="Film: an airpark village with a grass strip; Binom1 takes off and flies 110 km to Vilnius in about 45 minutes",
    figs=[("40–60<small>m</small>", "Take-off and landing on grass"),
          ("170<small>km/h</small>", "Cruise speed"),
          ("~600<small>km</small>", "Range, about 5 hours (calculated)"),
          ("<small class=\"cl\">C<sub>L</sub>&thinsp;=&thinsp;</small>3.5–4.2", "Lift coefficient with <b>blown wing</b>, against ~1.2 without")],
    turn_h="A wing, not an eVTOL.",
    turn_p="Two electric motors on a short canard blow the main wing for take-off and landing, then fold their propellers away. In cruise only the main engine runs. The electric motors also serve as an independent back-up power system.",
    turn_li=["Single seat, cabin 1.1 m wide", "Quick-detachable wing: fits a parking space", "Status: tooling in production"],
    turn_cad="CAD model", turn_alt="Binom1 design model rotating",
    ner_k="Flight controller", ner_h="NERINGA. One brain for both aircraft.",
    ner_alt="NERINGA flight controller installed in the AD-27 fuselage",
    ner_lv=[("Neringa Down Level", "Sensors, state estimation and stabilisation: the core every autopilot needs."),
            ("Algorithms", "Flight modes with total-energy control: manual, fly-by-wire, automatic, return and landing."),
            ("AI Pilot", "An autonomous agent on board for planning and analysis, kept outside the real-time control loop.")],
    det_k="Computer vision · Onboard AI", det_h="Optical traffic detection.",
    det_p="An onboard neural network recognises aircraft in the camera image in real time: the basis for optical traffic awareness, built into NERINGA.",
    det_alt="Phone screen: onboard AI marks an aircraft in the sky with a detection frame",
    ad_h="AD-27. The aircraft that already flies.",
    ad_p="A long-endurance fixed-wing UAV for forests, wildfire, fields and infrastructure. Successfully flight-tested in 2026, and the test bed for our own flight controller.",
    ad_t="AD-27", ad_tp="Long-endurance fixed-wing UAV.",
    caps_binom=[("", "", ""),
        ("40–60<small>m</small>", "Take-off and landing", "A mown grass strip is enough: lift-off at 52 km/h."),
        ("<small class=\"cl\">C<sub>L</sub>&thinsp;=&thinsp;</small>3.5–4.2", "Blown wing", "Two electric motors on the canard blow the main wing; without them the lift coefficient is about 1.2."),
        ("170<small>km/h</small>", "Cruise", "About 5 hours and 600 km on the main engine (calculated)."),
        ("250<small>kg</small>", "Take-off weight", "Single seat, cabin 1.1 m wide, quick-detachable wing.")],
    caps_ad=[("", "", ""),
        ("25–40<small>kg</small>", "Take-off weight", "Catapult or wheels; three engine options, four to five modifications."),
        ("12+<small>h</small>", "Endurance", "Long monitoring flights over forests, fields and infrastructure."),
        ("2026", "Successfully flight-tested", "The test bed for our own flight controller, NERINGA.")],
    col_head="AD-27 · from the workshop to the sky",
    col=[("01 · Workshop", "Built in-house.", "Airframe, tooling and integration in our own 777 m² workshop."),
         ("02 · Launch", "Off the catapult.", "No runway needed: the catapult puts AD-27 in the air from an open field."),
         ("03 · Flight", "Successfully flight-tested in 2026.", "Long-endurance flights over forests, fields and infrastructure."),
         ("04 · Field", "Wheels or catapult.", "Fixed landing gear for grass strips, catapult for unprepared sites."),
         ("05 · Platform", "One airframe, several missions.", "Three engine options, four to five modifications, 25–40 kg take-off weight.")],
    col_alt=["AD-27 airframe on the scales in the workshop", "AD-27 on the catapult", "AD-27 in flight", "AD-27 on a grass strip, front view", "AD-27 on a grass airfield"],
    raise_h="We are raising a pre-seed round.",
)
EN["faq"] = [
 EN["faq"][0], EN["faq"][1], EN["faq"][2], EN["faq"][3], EN["faq"][4],
 ("What is NERINGA?", "Our own three-level flight controller: control algorithms plus an AI agent that advises the pilot, helps in the hardest phases or flies the whole flight. AD-27 is its test bed; Houston is its ground station."),
 ("What is AD-27 used for?", "Long-endurance monitoring of forests and wildfire, agriculture, power lines, railways and search and rescue. It launches from a catapult or from wheels and was successfully flight-tested in 2026."),
 ("Can I fly one, and can I invest?", "Binom1 tooling is in production and the prototype is the next step. For partnerships, pilot projects or the investor deck, write to avmpilot@gmail.com."),
]

LT.update(
    description="Aeromagija Lietuvoje kuria aviacijos sistemas: hibridinį trumpo kilimo lėktuvą Binom1 kasdieniam judėjimui oru, skrydžio valdiklį NERINGA ir ilgai skrendantį bepilotį orlaivį AD-27.",
    f_copy="© 2026 Aeromagija™ · Vilnius, Lietuva",
    nav_team="Komanda",
    cgi_v="Vizualizacija (CGI)", scroll="Slinkite", loading="Įkeliamas filmas",
    bo_h="Binom1", bo_p="Hibridinis trumpo kilimo lėktuvas kasdieniam judėjimui oru.",
    lead_h="Namai už 110 km. Biure – greičiau nei per valandą.",
    lead_p="Automobiliu 45 minutės reiškia gyventi 20–40 km nuo miesto. Binom1 per tą patį laiką įveikia apie 110 km ir nusileidžia ant žolės juostos miesto pakraštyje.",
    vil_alt="Filmas: aeroparko kvartalas su žolės juosta; Binom1 pakyla ir per maždaug 45 minutes nuskrenda 110 km iki Vilniaus",
    figs=[("40–60<small>m</small>", "Kilimas ir tūpimas ant žolės"),
          ("170<small>km/h</small>", "Kreiserinis greitis"),
          ("~600<small>km</small>", "Nuotolis, apie 5 valandos (apskaičiuota)"),
          ("<small class=\"cl\">C<sub>L</sub>&thinsp;=&thinsp;</small>3,5–4,2", "Keliamosios jėgos koeficientas su <b>pučiamu sparnu</b>, be jo – ~1,2")],
    turn_h="Sparnas, o ne eVTOL.",
    turn_p="Du elektros varikliai ant trumpo priekinio sparnelio kilimo ir tūpimo metu pučia orą per pagrindinį sparną, o paskui suskleidžia propelerius. Kreiseriniame skrydyje veikia tik pagrindinis variklis. Elektros varikliai kartu yra nepriklausoma atsarginė jėgainė.",
    turn_li=["Vienvietis, kabinos plotis 1,1 m", "Greitai nuimamas sparnas: telpa į automobilio stovėjimo vietą", "Būsena: gaminama įranga"],
    turn_cad="CAD modelis", turn_alt="Besisukantis Binom1 projektinis modelis",
    ner_k="Skrydžio valdiklis", ner_h="NERINGA. Vienos smegenys abiem orlaiviams.",
    ner_alt="Skrydžio valdiklis NERINGA, įmontuotas AD-27 fiuzeliaže",
    ner_lv=[("Neringa Down Level", "Jutikliai, būsenos vertinimas ir stabilizavimas: pagrindas, kurio reikia kiekvienam autopilotui."),
            ("Algoritmai", "Skrydžio režimai su visos energijos valdymu: rankinis, fly-by-wire, automatinis, grįžimas ir tūpimas."),
            ("DI pilotas", "Autonominis agentas borte planavimui ir analizei, veikiantis už realaus laiko valdymo kontūro ribų.")],
    det_k="Kompiuterinė rega · Borto DI", det_h="Optinis oro eismo aptikimas.",
    det_p="Borto neuroninis tinklas realiuoju laiku atpažįsta orlaivius kameros vaizde: optinio oro eismo stebėjimo pagrindas, integruotas į NERINGA.",
    det_alt="Telefono ekranas: borto DI pažymi orlaivį danguje aptikimo rėmeliu",
    ad_h="AD-27. Orlaivis, kuris jau skraido.",
    ad_p="Ilgai skrendantis fiksuoto sparno bepilotis orlaivis miškams, gaisrams, laukams ir infrastruktūrai. 2026 m. sėkmingai išbandytas ore; jis – mūsų skrydžio valdiklio bandymų platforma.",
    ad_t="AD-27", ad_tp="Ilgai skrendantis fiksuoto sparno bepilotis orlaivis.",
    caps_binom=[("", "", ""),
        ("40–60<small>m</small>", "Kilimas ir tūpimas", "Pakanka nušienautos žolės juostos: atsiplėšimas 52 km/h."),
        ("<small class=\"cl\">C<sub>L</sub>&thinsp;=&thinsp;</small>3,5–4,2", "Pučiamas sparnas", "Du elektros varikliai ant priekinio sparnelio pučia orą per pagrindinį sparną; be jų keliamosios jėgos koeficientas – apie 1,2."),
        ("170<small>km/h</small>", "Kreiserinis greitis", "Apie 5 valandos ir 600 km pagrindiniu varikliu (apskaičiuota)."),
        ("250<small>kg</small>", "Kilimo svoris", "Vienvietis, kabinos plotis 1,1 m, greitai nuimamas sparnas.")],
    caps_ad=[("", "", ""),
        ("25–40<small>kg</small>", "Kilimo svoris", "Katapulta arba ratai; trys variklių variantai, keturios–penkios modifikacijos."),
        ("12+<small>h</small>", "Skrydžio trukmė", "Ilgi stebėjimo skrydžiai virš miškų, laukų ir infrastruktūros."),
        ("2026", "Sėkmingai išbandytas ore", "Mūsų skrydžio valdiklio NERINGA bandymų platforma.")],
    col_head="AD-27 · nuo dirbtuvių iki dangaus",
    col=[("01 · Dirbtuvės", "Pagaminta patiems.", "Sklandmuo, įranga ir integracija – mūsų 777 m² dirbtuvėse."),
         ("02 · Paleidimas", "Nuo katapultos.", "Kilimo tako nereikia: katapulta pakelia AD-27 į orą iš atviro lauko."),
         ("03 · Skrydis", "2026 m. sėkmingai išbandytas ore.", "Ilgi skrydžiai virš miškų, laukų ir infrastruktūros."),
         ("04 · Laukas", "Ratai arba katapulta.", "Nuolatinė važiuoklė žolės juostoms, katapulta neparuoštoms vietoms."),
         ("05 · Platforma", "Vienas sklandmuo, kelios misijos.", "Trys variklių variantai, keturios–penkios modifikacijos, 25–40 kg kilimo svoris.")],
    col_alt=["AD-27 sklandmuo ant svarstyklių dirbtuvėse", "AD-27 ant katapultos", "AD-27 skrydyje", "AD-27 ant žolės juostos, vaizdas iš priekio", "AD-27 žolės aerodrome"],
    raise_h="Pritraukiame pradinio (pre-seed) etapo investicijas.",
)
LT["faq"] = [
 LT["faq"][0], LT["faq"][1], LT["faq"][2], LT["faq"][3], LT["faq"][4],
 ("Kas yra NERINGA?", "Mūsų trijų lygių skrydžio valdiklis: valdymo algoritmai ir DI agentas, kuris pataria pilotui, padeda sunkiausiose fazėse arba skrenda visą skrydį. AD-27 – jo bandymų platforma; Houston – jo antžeminė stotis."),
 ("Kam naudojamas AD-27?", "Ilgos trukmės miškų ir gaisrų, žemės ūkio, elektros linijų, geležinkelių stebėjimui, paieškai ir gelbėjimui. Kyla iš katapultos arba ant ratų; 2026 m. sėkmingai išbandytas ore."),
 ("Ar galiu juo skristi ir ar galiu investuoti?", "Binom1 įrankiai gaminami, kitas žingsnis – prototipas. Dėl partnerystės, bandomųjų projektų ar investuotojo pristatymo rašykite avmpilot@gmail.com."),
]

# V2.1 (13.12.2026): film instead of collage, contact dialog, 4th team member
EN.update(
    t4n="Oleksandr Prishelets", t4r="R&D engineer", t4p="",
    film_k="Our days and milestones", film_h="From the workshop to the sky.",
    film_play="Play", film_pause="Pause",
    film=[
     ("img", "assets/v2/p-hangar.webp", "Workshop", "Every aircraft starts here.", "Our own 777 m² workshop near Vilnius: airframes, tooling, integration."),
     ("img", "assets/img/workshop-nose-1600.webp", "Craft", "Made by hand.", "Composite airframes and moulds, built by the same small team."),
     ("img", "assets/img/field-flag-1600.webp", "Test field", "Out to the field.", "Valkininkai airfield, Lithuania."),
     ("img", "assets/img/field-catapult-1600.webp", "Set-up", "No runway needed.", "A mechanical catapult, an open field and pre-flight checks."),
     ("vid", "assets/video/launch.mp4", "Launch", "Off the catapult.", "AD-27 leaves the rail and climbs away."),
     ("vid", "assets/v2/c-flyby.mp4", "Flight", "Successfully flight-tested in 2026.", "Long flights over forests and fields."),
     ("vid", "assets/video/onboard.mp4", "On board", "Automatic return home.", "Onboard camera, about 6 km from home."),
     ("img", "assets/v2/p-field.webp", "Landing", "Back on the grass.", "Wheels or catapult: one airframe, several missions."),
     ("vid", "assets/video/houston.mp4", "Code", "Evening: code.", "Houston ground station, written by our team. Simulator flight."),
     ("img", "assets/img/catapult-dusk-1600.webp", "Dusk", "Next day, next test.", "From drawing to flight, in one team."),
    ],
    m_title="Write to us", m_gmail="Write in Gmail", m_app="Open your mail app", m_copy="Copy address",
    p_title="Call us", p_copy="Copy number", m_copied="Copied", m_close="Close",
)
LT.update(
    t4n="Oleksandr Prishelets", t4r="MTEP inžinierius", t4p="",
    film_k="Mūsų kasdienybė ir pasiekimai", film_h="Nuo dirbtuvių iki dangaus.",
    film_play="Leisti", film_pause="Pauzė",
    film=[
     ("img", "assets/v2/p-hangar.webp", "Dirbtuvės", "Kiekvienas orlaivis prasideda čia.", "Mūsų 777 m² dirbtuvės prie Vilniaus: sklandmenys, įranga, integracija."),
     ("img", "assets/img/workshop-nose-1600.webp", "Amatas", "Pagaminta rankomis.", "Kompozitiniai sklandmenys ir formos – tos pačios nedidelės komandos darbas."),
     ("img", "assets/img/field-flag-1600.webp", "Bandymų laukas", "Į lauką.", "Valkininkų aerodromas, Lietuva."),
     ("img", "assets/img/field-catapult-1600.webp", "Pasiruošimas", "Kilimo tako nereikia.", "Mechaninė katapulta, atviras laukas ir patikra prieš skrydį."),
     ("vid", "assets/video/launch.mp4", "Paleidimas", "Nuo katapultos.", "AD-27 nulekia nuo bėgio ir kyla."),
     ("vid", "assets/v2/c-flyby.mp4", "Skrydis", "2026 m. sėkmingai išbandytas ore.", "Ilgi skrydžiai virš miškų ir laukų."),
     ("vid", "assets/video/onboard.mp4", "Borte", "Automatinis grįžimas namo.", "Borto kamera, apie 6 km nuo namų."),
     ("img", "assets/v2/p-field.webp", "Nusileidimas", "Vėl ant žolės.", "Ratai arba katapulta: vienas sklandmuo, kelios misijos."),
     ("vid", "assets/video/houston.mp4", "Kodas", "Vakaras: kodas.", "Antžeminė stotis Houston, parašyta mūsų komandos. Simuliatoriaus skrydis."),
     ("img", "assets/img/catapult-dusk-1600.webp", "Sutemos", "Kita diena – kitas bandymas.", "Nuo brėžinio iki skrydžio – vienoje komandoje."),
    ],
    m_title="Parašykite mums", m_gmail="Rašyti per Gmail", m_app="Atidaryti pašto programą", m_copy="Kopijuoti adresą",
    p_title="Paskambinkite", p_copy="Kopijuoti numerį", m_copied="Nukopijuota", m_close="Uždaryti",
)

# V2.2 (13.12.2026): film split in two shorter films (field / workshop)
def _split(t, k_a, h_a, k_b):
    f = {x[2]: x for x in t["film"]}
    order_a = [3, 4, 5, 6, 7]   # field, set-up, launch, flight, on board
    order_b = [1, 2, 8, 9, 10]  # workshop, craft, landing, code, dusk
    t["film_a"] = [t["film"][i - 1] for i in order_a]
    t["film_b"] = [t["film"][i - 1] for i in order_b]
    t["film_a_k"], t["film_a_h"], t["film_b_k"] = k_a, h_a, k_b
_split(EN, "Our days in the field", "From the catapult to the sky.", "Our days in the workshop")
_split(LT, "Mūsų dienos lauke", "Nuo katapultos iki dangaus.", "Mūsų dienos dirbtuvėse")

# V2.3 (13.12.2026): Prishelets bio, NERINGA scene instead of Houston in the workshop film
EN["t4p"] = "30+ years as a design engineer and in R&D. Dozens of projects brought to life. Exceptional mastery in creating forms."
LT["t4p"] = "Daugiau nei 30 metų konstruktoriaus ir MTEP darbo. Dešimtys įgyvendintų projektų. Aukščiausio lygio formų kūrimo meistriškumas."
EN["film_b"][3] = ("img", "assets/v2/p-ner2.webp", "NERINGA", "Our own brain on board.", "NERINGA flight controller, installed in the airframe.")
LT["film_b"][3] = ("img", "assets/v2/p-ner2.webp", "NERINGA", "Savos smegenys borte.", "Skrydžio valdiklis NERINGA, įmontuotas sklandmenyje.")

# V2.4 (13.12.2026): NERINGA photo + Houston screen in one scene of the workshop film
EN["film_b"][3] = ("combo", "assets/v2/p-ner2.webp|assets/video/houston.mp4", "NERINGA · Houston", "Our own brain and ground station.", "NERINGA flight controller in the airframe, and Houston, our ground station software. Simulator flight.")
LT["film_b"][3] = ("combo", "assets/v2/p-ner2.webp|assets/video/houston.mp4", "NERINGA · Houston", "Savos smegenys ir antžeminė stotis.", "Skrydžio valdiklis NERINGA sklandmenyje ir mūsų antžeminės stoties programa Houston. Simuliatoriaus skrydis.")

# V2.5 (13.12): Houston joins the NERINGA section; workshop film gets two field frames instead
EN.update(hou_k="Ground station", hou_p="Our ground station software, working with NERINGA. Simulator flight.")
LT.update(hou_k="Antžeminė stotis", hou_p="Mūsų antžeminės stoties programa, dirbanti su NERINGA. Simuliatoriaus skrydis.")
EN["film_b"][3:4] = [
    ("img", "assets/img/field-crew-1600.webp", "Pre-flight", "Checks before every flight.", "The crew prepares the aircraft next to the catapult."),
    ("img", "assets/img/field-wide-1600.webp", "Test field", "Open sky, open field.", "The whole fleet out for a test day."),
]
LT["film_b"][3:4] = [
    ("img", "assets/img/field-crew-1600.webp", "Prieš skrydį", "Patikrinimai prieš kiekvieną skrydį.", "Komanda ruošia orlaivį prie katapultos."),
    ("img", "assets/img/field-wide-1600.webp", "Bandymų laukas", "Atviras dangus, atviras laukas.", "Visas parkas išvežtas bandymų dienai."),
]

# V2.6 (13.12): field film — launch clip removed (it repeats the AD-27 launch video above); remaining scenes get more scroll
for _d in (EN, LT):
    _d["film_a"] = [x for x in _d["film_a"] if x[1] != "assets/video/launch.mp4"]

# 14.12.2026: short landing — history, team, field film and Q&A moved to their own pages
EN.update(
    more_k="More about us",
    back="← Back to the main page",
    tiles=[("history", "exp-xiat-800", "History", "From XiAT-650 to today. Each aircraft taught us something the next one uses."),
           ("team", "workshop-nose-800", "Team and workshop", "One full-cycle team and our own 777 m² workshop near Vilnius."),
           ("ad-27-field", "field-catapult-800", "AD-27 in the field", "From the catapult to the sky."),
           ("faq", "binom-smoke-800", "Questions and answers", "Short answers about our aircraft, NERINGA and the team.")],
    page_titles=[("history", "History"), ("team", "Team and workshop"), ("field", "AD-27 in the field"), ("faq", "Questions and answers")],
)
LT.update(
    more_k="Daugiau apie mus",
    back="← Į pagrindinį puslapį",
    tiles=[("history", "exp-xiat-800", "Istorija", "Nuo XiAT-650 iki šiandien. Kiekvienas orlaivis išmokė to, ką naudoja kitas."),
           ("team", "workshop-nose-800", "Komanda ir dirbtuvės", "Viso ciklo komanda ir mūsų 777 m² dirbtuvės prie Vilniaus."),
           ("ad-27-field", "field-catapult-800", "AD-27 lauke", "Nuo katapultos iki dangaus."),
           ("faq", "binom-smoke-800", "Klausimai ir atsakymai", "Trumpi atsakymai apie mūsų orlaivius, NERINGA ir komandą.")],
    page_titles=[("history", "Istorija"), ("team", "Komanda ir dirbtuvės"), ("field", "AD-27 lauke"), ("faq", "Klausimai ir atsakymai")],
)
