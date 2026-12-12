"""Content for jaidenwin.com. Edit this file, then run `python3 build.py` (see README.md).

Text runs are (text, style) pairs: style {"link": url} makes a link, {"bold": True} makes it bold.
Image values are {"url": ..., "alt": ...}. A framerusercontent.com URL is read from framer-assets/;
a path like "media/afcea-panel.jpg" points at a file you add to the media/ folder (images, or pdf/mp4 files).
"""

NAME = 'Jaiden Nguyen'

SITE = {'favicon': 'https://framerusercontent.com/images/ayhEQLsPvl439niPUebWqzauqwg.png',
 'apple_icon': 'https://framerusercontent.com/images/8h4i0eIuWEljUjxLT3wSsNZF58.png',
 'social_image': 'https://framerusercontent.com/images/KjAEy6HMSsPeQZJXmbp7yAgdq8.jpg'}

FOOTER = '© 2026 Jaiden Nguyen · Last updated December 2026'

NAV = [('About', '/'),
 ('News', '/#news'),
 ('Experience', '/experience'),
 ('Projects', '/my-works'),
 ('FPGA', '/exploration'),
 ('Contact', '/contact'),
 ('Resume', 'https://framerusercontent.com/assets/hTbyuTp9oFwZCHi6bJEUVQ4dC0.pdf')]

SOCIAL = [('GitHub', 'https://github.com/JavaJaiden', 'github'),
 ('LinkedIn', 'https://www.linkedin.com/in/jaidennguyen/', 'linkedin'),
 ('narb.cc', 'https://narb.cc', 'globe'),
 ('Contact', '/contact', 'mail')]

LINKEDIN = 'https://www.linkedin.com/in/jaidennguyen/'

GITHUB = 'https://github.com/JavaJaiden'

META = {'/': {'title': 'Jaiden Nguyen | Software and Digital Hardware',
       'description': 'Meet Jaiden Nguyen, a computer engineering student at Maryland. Explore his engineering internships, software '
                      'products, and digital hardware work.',
       'noIndexSite': False},
 '/experience': {'title': 'Experience | Jaiden Nguyen',
                 'description': 'Every role in detail: narb, SEDS@UMD avionics, Northrop Grumman, Astranis, Erinys, the Northrop Grumman '
                                'Innovation Lab, Pfizer and Wabtec.'},
 '/my-works': {'title': 'Projects | Jaiden Nguyen',
               'description': 'Explore Jaiden Nguyen’s software and engineering projects, with product screenshots, bench photographs, and '
                              'test results.'},
 '/exploration': {'title': 'FPGA projects | Jaiden Nguyen',
                  'description': 'Explore recorded RTL, packet validation, GPS signal acquisition, and optical bench photographs in four '
                                 'FPGA case studies.'},
 '/contact': {'title': 'Contact | Jaiden Nguyen',
              'description': 'Get in touch with Jaiden Nguyen about software, hardware, and engineering opportunities.',
              'noIndexSite': False},
 'project_title': '{{Title}} | Jaiden Nguyen'}

INTRO = [[('I study computer engineering at the ', {}),
  ('University of Maryland', {'bold': True}),
  ('. I build software and work on the electronics that connect it to the physical world.', {})],
 [('I work full time at ', {}),
  ('narb', {'link': 'https://narb.cc'}),
  (', the startup I co-founded. I lead engineering on ', {}),
  ('Nexus', {'link': 'https://trynexus.cc'}),
  (', where teachers can replay how students wrote an assignment and ask them to explain their reasoning. I also lead product and iOS for ', {}),
  ('NoTestudo', {'link': 'https://notestudo.com'}),
  (', which counts visits to places like the library toward weekly goals. I’m also building ', {}),
  ('StarLarp', {'link': 'https://starlarp.com'}),
  (', a crew of AI pets that helps students plan their week around classes, work and a budget.', {})],
 [('xFoundry', {'link': 'https://www.xfoundry.org/'}),
  (' has been part of narb from the start. We founded NoTestudo in xFoundry’s ', {}),
  ('Mental Health Xperience', {'link': 'https://www.xfoundry.org/mental-health-xperience'}),
  (' (MHX), won the MHX Oura Ring Challenge (15 Oura Rings for our campus study) and are now running a closed campus pilot with xFoundry '
   'and Oura through January 2027. xFoundry backs us, hosted our team in its suite for the Maryland–UCLA game, and had my co-founder '
   'Dominic Liriano represent it at the launch of the Clark School’s Idea Factory.',
   {})],
 [('On the hardware side, I lead avionics at ', {}),
  ('SEDS@UMD', {'link': 'https://seds.umd.edu/'}),
  (', where I’m building my flight controller design skills on SATFAB, our student balloon payload. I revised its motherboard, wrote the '
   'firmware that logs sensor readings to flash and fixed acquisition bugs in our FPGA GPS receiver. Before that, I built test racks for '
   'satellite avionics at ',
   {}),
  ('Astranis', {'link': 'https://www.astranis.com/'}),
  ('.', {})],
 [('I’ve also interned at ', {}),
  ('Northrop Grumman', {'bold': True}),
  (' (twice) and ', {}),
  ('Pfizer', {'bold': True}),
  (', was a founding engineer at ', {}),
  ('Erinys', {'link': 'https://www.erinys.ai/'}),
  (' (Y Combinator, Spring 2026), and lead 250+ student engineers as president of the ', {}),
  ('Northrop Grumman Innovation Lab', {'bold': True}),
  ('.', {})]]

HEADSHOT = {'url': 'https://framerusercontent.com/images/Ej6AvYMmHVF3plguuVrwX8iwE.jpeg', 'alt': 'Jaiden Nguyen'}

MORE_ABOUT = ('More about me', '/experience')

HONORS = [{'title': 'MHX Oura Ring Challenge',
  'sub': 'xFoundry · 15 Oura Rings for our NoTestudo campus study',
  'image': {'url': 'https://framerusercontent.com/images/ttCh3HLVhZerACYVwu6bBADvvM.webp', 'alt': 'The NoTestudo weekly goals and visit history screens.'},
  'icon': None,
  'year': None},
 {'title': 'Y Combinator, Spring 2026 batch',
  'sub': 'Founding engineer at Erinys',
  'image': {'url': 'https://framerusercontent.com/images/51GYkzhwkPIej56eTvtA8PunCA.webp', 'alt': ''},
  'icon': None,
  'year': '2026'},
 {'title': 'USCG research grant',
  'sub': 'Autonomous survey vessel team',
  'image': {'url': 'https://framerusercontent.com/images/ClFiTZikjUrYYToXlnTlgJbVVis.webp', 'alt': ''},
  'icon': None,
  'year': None},
 {'title': 'Dean’s List · Kimmy Duong Award · Clark LEADER',
  'sub': 'University of Maryland, Computer Engineering ’27',
  'image': None,
  'icon': 'Award',
  'year': None}]

NEWS = [{'title': 'Working full time on narb',
  'date': 'Now',
  'text': 'I’m building Nexus, NoTestudo and StarLarp at narb, the startup I co-founded.',
  'image': {'url': 'media/narb-card.webp', 'alt': 'narb’s home page: narb builds AI products people actually use.'},
  'href': 'https://narb.cc'},
 {'title': 'Jabing, our web studio',
  'date': 'Dec 2026',
  'text': 'Our team at narb started Jabing to build and maintain websites for local businesses, nonprofits and startups. We’ve put desktop and mobile previews of ten sites in one place.',
  'image': {'url': 'media/jabing-card.webp', 'alt': 'Jabing’s home page with the headline “Better websites for local business.”'},
  'href': 'https://jabing.org/'},
 {'title': 'Presenting Nexus at AFCEA Central Maryland',
  'date': 'Dec 2026',
  'text': 'Kit Kellam, Liam Kehoe and I presented Nexus, AI for classrooms with teachers in control, at the December luncheon.',
  'image': {'url': 'media/afcea-cmd-luncheon.jpg',
            'alt': 'Jaiden Nguyen with other student presenters and chapter members on stage at the AFCEA Central Maryland luncheon.'},
  'href': 'https://www.linkedin.com/feed/update/urn:li:activity:7534715769260032001/'},
 {'title': 'Building StarLarp',
  'date': 'Nov 2026',
  'text': 'I’m building a team of AI pets that work together. Give them your exam dates and work shifts, and they can make a study schedule and a grocery list for the week.',
  'image': {'url': 'https://framerusercontent.com/images/EEr47NLRA1LNMO3FhK4oenohvo.png', 'alt': 'StarLarp’s crew chat planning study blocks and meals for the week.'},
  'href': 'https://starlarp.com'},
 {'title': 'NoTestudo campus pilot',
  'date': 'Oct 2026',
  'text': 'We’re testing NoTestudo at UMD with xFoundry and Oura through January 2027. The waitlist is open for the free iPhone app.',
  'image': {'url': 'https://framerusercontent.com/images/ttCh3HLVhZerACYVwu6bBADvvM.webp', 'alt': 'The NoTestudo weekly goals and visit history screens.'},
  'href': 'https://notestudo.com'},
 {'title': 'On stage at the Idea Factory',
  'date': 'Oct 2026',
  'text': 'My co-founder Dominic Liriano represented xFoundry at the launch of the Clark School’s Idea Factory.',
  'image': {'url': 'https://framerusercontent.com/images/QHNHxDM0W6Av8xiIURH2ulMfigI.jpg', 'alt': ''},
  'href': 'https://notestudo.com/magazine/dom-speaks-at-idea-factory-launch'},
 {'title': 'Game day in xFoundry’s suite',
  'date': 'Sep 2026',
  'text': 'xFoundry invited our campus pilot team to the Maryland–UCLA game in College Park.',
  'image': {'url': 'https://framerusercontent.com/images/y4QLaqO8iSDNO1vqQjmMmLMM9hk.jpg', 'alt': ''},
  'href': 'https://www.linkedin.com/posts/marchonward_game-day-in-xfoundrys-suite-on-september-activity-7518657537769054208-PZJ5'},
 {'title': 'Leading avionics at SEDS@UMD',
  'date': 'Aug 2026',
  'text': 'I took on avionics for SATFAB, our balloon payload, and wrote the team’s Fall 2026 plan and onboarding index.',
  'image': {'url': 'https://framerusercontent.com/images/jFEUFA9OCl2LZ1qAXn2mvREXY.webp', 'alt': ''},
  'href': 'https://seds.umd.edu/'}]

EXPERIENCE = [{'title': 'Co-Founder · narb',
  'text': 'Working on it full time. narbl served 1M+ prompts to 6,000+ monthly users before becoming Nexus.',
  'tech': 'TypeScript · React Native · Swift · Python',
  'years': '2025 – present',
  'image': {'url': 'media/narb-card.webp', 'alt': 'narb’s home page: narb builds AI products people actually use.'},
  'href': 'https://narb.cc'},
 {'title': 'Avionics Lead · SEDS@UMD',
  'text': 'Lead SATFAB avionics: motherboard, flight logger and FPGA GPS receiver fixes.',
  'tech': 'KiCad · C/C++ · SpinalHDL · Python · cocotb',
  'years': '2026 – present',
  'image': {'url': 'https://framerusercontent.com/images/jFEUFA9OCl2LZ1qAXn2mvREXY.webp', 'alt': ''},
  'href': 'https://seds.umd.edu/'},
 {'title': 'Software Engineering Intern · Northrop Grumman',
  'text': 'Cut release prep from 1.5–3 hours to about 10 minutes with a 143-case regression suite.',
  'tech': 'Python · MATLAB · C++ · Subversion',
  'years': '2026',
  'image': {'url': 'https://framerusercontent.com/images/5O8SKmtMeUhyH8BEHV25ZlmJGU.webp', 'alt': ''},
  'href': '/experience'},
 {'title': 'Electrical Integration Intern, Avionics · Astranis',
  'text': 'Built a satellite harness verification rack and an FPGA crypto converter rack.',
  'tech': 'Python · I2C · Serial · EGSE · FPGA',
  'years': '2026',
  'image': {'url': 'media/astranis-rack-card.webp', 'alt': 'The thermal panel test rack at Astranis.'},
  'href': 'https://www.astranis.com/'},
 {'title': 'Founding Engineer · Erinys',
  'text': 'MCP integrations for an AI law firm in Y Combinator’s Spring 2026 batch.',
  'tech': 'Model Context Protocol · JSON-RPC · JSON Schema',
  'years': '2026',
  'image': {'url': 'https://framerusercontent.com/images/51GYkzhwkPIej56eTvtA8PunCA.webp', 'alt': ''},
  'href': 'https://www.erinys.ai/'}]

FEATURED = [{'title': 'Nexus',
  'text': 'The Work extension shows teachers how students wrote an assignment and which ideas they can explain.',
  'tech': 'TypeScript · Python',
  'image': {'url': 'https://framerusercontent.com/images/VgdGf0i37FDPfgphP1i0UzLDkQ8.webp', 'alt': 'The Nexus teacher dashboard for a sample biology class.'},
  'href': 'https://trynexus.cc'},
 {'title': 'NoTestudo',
  'text': 'An iPhone habit tracker that counts visits to the gym, library or classroom toward weekly goals.',
  'tech': 'Swift · React Native',
  'image': {'url': 'https://framerusercontent.com/images/ttCh3HLVhZerACYVwu6bBADvvM.webp', 'alt': 'The NoTestudo weekly goals and visit history screens.'},
  'href': 'https://notestudo.com'},
 {'title': 'StarLarp',
  'text': 'A crew of AI pets that plans study sessions, workouts and meals around a student’s schedule and budget.',
  'tech': 'Windows desktop app · free plan',
  'image': {'url': 'https://framerusercontent.com/images/EEr47NLRA1LNMO3FhK4oenohvo.png', 'alt': 'StarLarp’s crew chat planning study blocks and meals for the week.'},
  'href': 'https://starlarp.com'},
 {'title': 'SATFAB Avionics',
  'text': 'Balloon-payload motherboard, flight logger and GPS receiver work for SEDS@UMD.',
  'tech': 'KiCad · C/C++ · SpinalHDL · Python',
  'image': {'url': 'https://framerusercontent.com/images/jFEUFA9OCl2LZ1qAXn2mvREXY.webp', 'alt': ''},
  'href': '/project/seds-avionics'},
 {'title': 'FeedGuard',
  'text': 'SystemVerilog validator for market-data packet sequences.',
  'tech': 'SystemVerilog · Python · Yosys',
  'image': {'url': 'https://framerusercontent.com/images/2hlFygbamBVGtyGWjaRib6nEqvc.webp', 'alt': ''},
  'href': '/project/feedguard'},
 {'title': 'Rally',
  'text': 'An FPGA paddle controller for Pong, played over the internet.',
  'tech': 'SystemVerilog · Python · UART · TCP',
  'image': {'url': 'https://framerusercontent.com/images/DHegTTnaAoCqhfNNXROPp3ozes.webp', 'alt': ''},
  'href': '/project/rally'}]

EXPERIENCE_PAGE = {'lead': 'Every role in detail, newest first.', 'side': ('LinkedIn', 'https://www.linkedin.com/in/jaidennguyen/')}

CALLOUT = [('I’m working on narb full time.', {'bold': True}),
 (' The best way to reach me is ', {}),
 ('LinkedIn', {'link': 'https://www.linkedin.com/in/jaidennguyen/'}),
 ('. My code is on ', {}),
 ('GitHub', {'link': 'https://github.com/JavaJaiden'}),
 ('.', {})]

CALLOUT_HOME = [('I’m working on narb full time.', {'bold': True}),
 (' The best way to reach me is ', {}),
 ('LinkedIn', {'link': 'https://www.linkedin.com/in/jaidennguyen/'}),
 ('. My code is on ', {}),
 ('GitHub', {'link': 'https://github.com/JavaJaiden'}),
 ('.', {})]

PROJECTS_PAGE = {'lead': 'Case studies across software, digital hardware and mechanical design. Filter by category or tech stack.',
 'side': ('FPGA projects', '/exploration')}

FPGA_PAGE = {'title': 'FPGA projects',
 'lead': 'Each case study shows the project’s own output: testbench waveforms, source code, test runs and bench photos.',
 'side': ('All projects', '/my-works')}

CONTACT_PAGE = {'text': [('Have a project, opportunity or idea in mind? The best way to reach me is ', {}),
          ('LinkedIn', {'link': 'https://www.linkedin.com/in/jaidennguyen/'}),
          ('. My code is on ', {}),
          ('GitHub', {'link': 'https://github.com/JavaJaiden'}),
          ('.', {})],
 # contact options shown as cards under the text: (title, line under it, link, icon)
 'links': [('LinkedIn', 'Send me a message', 'https://www.linkedin.com/in/jaidennguyen/', 'linkedin'),
           ('GitHub', 'github.com/JavaJaiden', 'https://github.com/JavaJaiden', 'github'),
           ('narb', 'What I’m building now', 'https://narb.cc', 'globe')]}

# Images that replace a Framer image everywhere it appears, including the interactive sections.
IMAGE_SWAPS = {
    # project thumbnails drawn from the real testbench waveforms on each case study
    'https://framerusercontent.com/images/2hlFygbamBVGtyGWjaRib6nEqvc.webp': 'media/feedguard-waveform.png',
    'https://framerusercontent.com/images/DHegTTnaAoCqhfNNXROPp3ozes.webp': 'media/rally-waveform.png',
    # Current site previews for the home page, experience gallery and case studies.
    'https://framerusercontent.com/images/9TSxyMypNgboE9qIx7KSpn9nwvk.webp': 'media/narb-site.webp',
    'https://framerusercontent.com/images/zvCaNwzK81lzQlkQj6WuToWw.webp': 'media/erinys-site.webp',
    'https://framerusercontent.com/images/F9LJ4C7dRy6OASyIkbIQldDUg.webp': 'media/erinys-site.webp',
    'https://framerusercontent.com/images/EEr47NLRA1LNMO3FhK4oenohvo.png': 'media/starlarp-card.webp',
}

CATEGORIES = {'software-hardware': 'Software + hardware',
 'digital-hardware': 'Digital hardware',
 'software': 'Software',
 'mechanical-design': 'Mechanical design'}

TECH = {'openplotter': 'OpenPlotter',
 'ardupilot': 'ArduPilot',
 'autocad': 'AutoCAD',
 'solidworks': 'SolidWorks',
 'linux': 'Linux',
 'git-svn': 'Git/SVN',
 'numpy-pandas': 'NumPy/Pandas',
 'aws': 'AWS',
 'postgresql': 'PostgreSQL',
 'nodejs': 'Node.js',
 'react': 'React',
 'bench-bring-up': 'Bench bring-up',
 'harness-testing': 'Harness testing',
 'egse-integration': 'EGSE integration',
 'uart': 'UART',
 'i2c': 'I2C',
 'spi': 'SPI',
 'cocotb': 'cocotb',
 'yosys': 'Yosys',
 'icarus-verilog': 'Icarus Verilog',
 'modelsim': 'ModelSim',
 'quartus': 'Quartus',
 'xilinx-vivado': 'Xilinx Vivado',
 'assembly': 'Assembly',
 'spinalhdl': 'SpinalHDL',
 'systemverilog': 'SystemVerilog',
 'vhdl': 'VHDL',
 'swift': 'Swift',
 'ocaml': 'OCaml',
 'java': 'Java',
 'rust': 'Rust',
 'c-cpp': 'C/C++',
 'javascript': 'JavaScript',
 'typescript': 'TypeScript',
 'python': 'Python',
 'react-native': 'React Native',
 'model-context-protocol': 'Model Context Protocol'}

PROJECTS = [{'slug': 'nexus',
  'title': 'Nexus',
  'summary_html': '<p dir="auto">I lead engineering at Nexus, a school AI platform for middle and high schools. Its Work extension lets a '
                  'teacher replay how a student wrote an assignment and see whether they can explain it in their own words.</p>',
  'summary': 'I lead engineering at Nexus, a school AI platform for middle and high schools. Its Work extension lets a teacher replay how a '
             'student wrote an assignment and see whether they can explain it in their own words.',
  'category': 'software',
  'tech': ['typescript', 'python'],
  'duration': '2026 · School pilot',
  'thumb': {'url': 'https://framerusercontent.com/images/VgdGf0i37FDPfgphP1i0UzLDkQ8.webp',
            'alt': 'The Nexus Work extension teacher view for a sample biology class.'},
  'cover': {'url': 'media/nexus-hero.webp',
            'alt': 'Two real Nexus demo screens showing the teacher’s assignment overview and the writing replay.'},
  'has_mockup': False,
  'preview': 'https://trynexus.cc/nexus/demo',
  'overview': 'Nexus grew out of narbl, the multi-LLM chatbot aggregator from narb, the startup I co-founded. narbl processed over a '
              'million prompts for 6,000+ monthly users before we pivoted it into Nexus, and I lead engineering on Nexus. A finished essay '
              'tells a teacher very little about how the student got there. The Work extension puts the drafting history and the student’s own '
              'explanation side by side, so the teacher can decide what to ask next.',
  'approach': 'Everything is organized around one assignment. For each student we keep two kinds of evidence: the writing process '
              '(sessions, pasted blocks and revisions) and the claims the student can explain in their own words. Every row in the class '
              'view opens a replay of the underlying work.\n'
              '\n'
              'I kept those two signals separate on purpose. A student can paste a passage and still understand it. Another can type every '
              'word and still struggle to explain the main claim. Blending both into one score would hide each case.',
  'solution': 'The hardest design problem was flagging unusual work without turning an ordinary edit into an accusation. A paste is easy '
              'to detect. Where it came from, and why the student used it, needs context. So every flag arrives with the session history '
              'and the student’s own response, and the teacher makes the call.\n'
              '\n'
              'In the sample biology assignment, one student wrote in a single 31-minute session and could not explain any of the four '
              'claims in their essay. That gives the teacher two specific questions to ask, not a verdict.',
  'lesson': 'Watching a full replay for every student would make reviewing a class slow. The class overview lets a teacher choose which '
            'work deserves a closer look, at the cost of one extra step when they need the detail.\n'
            '\n'
            'The public demo uses seven fictional submissions. You can follow one assignment from the class summary down to a single '
            'writing session without exposing any real student’s work.'},
 {'slug': 'notestudo',
  'title': 'NoTestudo',
  'summary_html': '<p dir="auto">I co-founded NoTestudo at UMD and lead product and iOS. The iPhone app turns visits to places like the '
                  'library or the gym into weekly goals, so there’s nothing to log by hand.</p>',
  'summary': 'I co-founded NoTestudo at UMD and lead product and iOS. The iPhone app turns visits to places like the library or the gym '
             'into weekly goals, so there’s nothing to log by hand.',
  'category': 'software',
  'tech': ['swift', 'react-native'],
  'duration': '2026 · Campus pilot · iOS waitlist open',
  'thumb': {'url': 'https://framerusercontent.com/images/ttCh3HLVhZerACYVwu6bBADvvM.webp',
            'alt': 'Two NoTestudo iPhone screens: Home goal progress and the History map.'},
  'cover': {'url': 'https://framerusercontent.com/images/oyXLlNp9pC2F8iNCwSuwN7EvuY.webp',
            'alt': 'Build 22 development preview with the real Home, History and campus Map screens.'},
  'has_mockup': False,
  'preview': 'https://notestudo.com/',
  'overview': 'I co-founded NoTestudo, built its first React Native prototype, and now lead product and iOS. The app turns time at a place '
              'you choose into progress on a weekly goal: a library visit counts toward studying without starting or stopping a timer. In '
              'September 2026 our team won the MHX Oura Ring Challenge, and the 15 rings now support a campus study.',
  'approach': 'The unit behind every goal is a visit: a place, an arrival and a departure. One visit can add time to a goal, appear in '
              'History and change the weekly total, so all three have to agree. In the prototype, location tracking used motion signals to '
              'decide when to take a GPS fix, which kept the phone from polling while someone stayed in one place.\n'
              '\n'
              'The native app has a harder accounting job than a timer. A single visit can span two dates, and a goal’s week can start on '
              'a different calendar boundary than the phone that opens History.',
  'solution': 'One test visit lasted exactly 3,600 seconds across midnight. Truncating each day’s share separately turned that hour into '
              '3,599 seconds, so a 60-minute goal read 59 minutes. The fix was to keep the precise duration through aggregation and round '
              'only for display.\n'
              '\n'
              'We also had to tell an open visit apart from a finished day with zero minutes. A missing departure leaves part of the day '
              'unknown. Counting it as zero would show a student a weekly result before the week was actually decided.',
  'lesson': 'An instant local update feels responsive, but a phone can hold an incomplete history. The progress code separates confirmed '
            'time from a visit that is still in progress, and refreshes the weekly result whenever a visit is corrected. Home and History '
            'answer the same question from the same underlying time.\n'
            '\n'
            'The screens above are development builds with example data. The campus pilot, the game-day event and the Idea Factory launch '
            'show the other half of the work: getting the app into the hands of UMD students.'},
 {'slug': 'zengo',
  'title': 'FPGA Grounded Flight Box',
  'summary_html': '<p dir="auto">An FPGA ground station for an experimental steerable-rocket project. I’m building the digital interfaces '
                  'and operator status views that link the ground box to the vehicle, and verifying them in simulation first. Testing is '
                  'planned with the UMD Rocketry Club.</p>',
  'summary': 'An FPGA ground station for an experimental steerable-rocket project. I’m building the digital interfaces and operator status '
             'views that link the ground box to the vehicle, and verifying them in simulation first. Testing is planned with the UMD '
             'Rocketry Club.',
  'category': 'digital-hardware',
  'tech': [],
  'duration': 'July 2025 – present · Innovation Lab',
  'thumb': {'url': 'https://framerusercontent.com/images/Gi8A6TxpMogM7t6PPWwRwtIzv8w.webp',
            'alt': 'Oscilloscope and test bench during development'},
  'cover': {'url': 'https://framerusercontent.com/images/6Hmsp5fWy9g4EUuLkjAasQZGN1Y.webp',
            'alt': 'Original Innovation Lab photographs of the fiber-optic bench and oscilloscope display, shown side by side.'},
  'has_mockup': True,
  'preview': 'https://jaidenwin.com/project/zengo#interactive-demo',
  'overview': 'The Grounded Flight Box is an FPGA-based ground station that is still in development. My part is the digital interfaces '
              'between the ground node and the vehicle, and the status view an operator watches during a test. The photos come from the '
              'electronics bench where that work happens.',
  'approach': 'During bring-up I keep two questions separate. Does the digital design report the state I expect? And what do the '
              'instruments actually show on the bench? Simulation answers the first with a repeatable input and an expected result. The '
              'oscilloscope answers the second, under the conditions of that bench session.',
  'solution': 'The hard part at this stage is reading a mismatch. A simulation result is repeatable, but a bench measurement depends on '
              'the physical setup, and one scope trace is only a short window into the system. Treating either one as proof the whole '
              'system works would point the next debugging step in the wrong direction.',
  'lesson': 'Simulation is cheap to repeat, which makes it the right tool while the design is still changing. Bench verification takes '
            'instruments, access and a documented setup, so I save it for checks simulation can’t answer.\n'
            '\n'
            'Where it stands: the design work and simulation-first verification are underway, and integrated hardware testing with the '
            'Rocketry Club is the next milestone.'},
 {'slug': 'roverride',
  'title': 'Budget Autonomous Air Ground System',
  'summary_html': '<p dir="auto">A low-cost drone and rover pair that share one ArduPilot control stack. The goal is to show that '
                  'inexpensive off-the-shelf hardware can support coordinated autonomy in the air and on the ground.</p>',
  'summary': 'A low-cost drone and rover pair that share one ArduPilot control stack. The goal is to show that inexpensive off-the-shelf '
             'hardware can support coordinated autonomy in the air and on the ground.',
  'category': 'software-hardware',
  'tech': ['ardupilot'],
  'duration': 'October 2025 · Design brief',
  'thumb': {'url': 'https://framerusercontent.com/images/6wvImc8zavlCoaaNJhqKJECykK4.webp', 'alt': 'Ground rover on grass'},
  'cover': {'url': 'https://framerusercontent.com/images/OqMWzVoakd5FGPxyMy4VUuZDMdA.webp',
            'alt': 'Field photograph of the assembled rover with an inset showing its electronics enclosure.'},
  'has_mockup': True,
  'preview': 'https://jaidenwin.com/project/roverride#project-mockup',
  'overview': 'I started this project after working with ArduPilot on two research boats. The question: how much software and operator '
              'tooling can two very different vehicles share? So far I’ve built the ground rover, which is what the photos show.',
  'approach': 'ArduPilot is the shared foundation, and my work focuses on configuration and telemetry. When both vehicles report state the '
              'same way, an operator already knows where to look and how to read a test session on a new platform.\n'
              '\n'
              'The rover was the first integration target. Fitting the electronics into the open chassis and its enclosure drove most of '
              'the physical design decisions.',
  'solution': 'The hard part was deciding where reuse should stop. A wheeled chassis and an aircraft respond very differently to the same '
              'commanded motion. A shared operator interface helps, but each vehicle still needs its own tuning and validation, and a '
              'working ground configuration says nothing about flight.\n'
              '\n'
              'Cost shaped the build too. Off-the-shelf parts are cheap to replace, but they leave enclosure fit, wiring access and '
              'assembly up to you.',
  'lesson': 'Shared software pays off in tools and telemetry; mechanical packaging and test evidence stay specific to each vehicle. The '
            'ground rover is built; coordinated air-to-ground operation is the next test objective.'},
 {'slug': 'snackify',
  'title': 'Lab Boat',
  'summary_html': '<p dir="auto">A full-scale research vessel shared by several teams as a test platform. I maintained its ArduPilot '
                  'navigation stack and handled motor tuning, radar integration and telemetry, and presented a proof of concept at demo '
                  'day.</p>',
  'summary': 'A full-scale research vessel shared by several teams as a test platform. I maintained its ArduPilot navigation stack and '
             'handled motor tuning, radar integration and telemetry, and presented a proof of concept at demo day.',
  'category': 'software-hardware',
  'tech': ['ardupilot'],
  'duration': '2024–2025 · Field sessions',
  'thumb': {'url': 'https://framerusercontent.com/images/k53idWYv5OJBWecIffvUtMuE.webp',
            'alt': 'Team members gathered around the cabin workbench with electronics on the shelf beside them.'},
  'cover': {'url': 'https://framerusercontent.com/images/YiRBA4aWB14FNDvwObeE6KUxmkI.webp',
            'alt': 'Engineers at the shared cabin bench on Mike’s boat, with a closer view of the instrument enclosure.'},
  'has_mockup': True,
  'preview': 'https://jaidenwin.com/project/snackify#depth-sensor-test',
  'overview': 'After the survey vessel, I maintained Mike Kardas’s full-scale lab boat, a platform several research groups shared. Mike '
              'was my Innovation Lab mentor. I owned the ArduPilot configuration and worked on motor tuning, telemetry, radar integration '
              'and hardware interfaces.',
  'approach': 'On a shared vessel, the known-good configuration is part of the equipment. I maintained the navigation stack and documented '
              'the hardware interfaces, so a team testing a new payload could compare against the exact boat the previous group had used. '
              'Otherwise a payload change and a platform change could land in the same test.\n'
              '\n'
              'The work moved between the bench and the boat. A prototype hull on the bench exposed the onboard computer and wiring; '
              'aboard, the same integration had to fit the equipment bay and the operator’s workspace.',
  'solution': 'The hard part was supporting teams with different instruments and schedules on one platform. When an instrument stopped '
              'reporting mid-outing, the missing reading alone couldn’t tell us whether the sensor, its interface or the radio link had '
              'changed. Keeping a consistent baseline cut down what could have changed between outings.\n'
              '\n'
              'In one August session a radio stopped reporting during a test and came back after a retest. We logged the dropout and the '
              'recovery; pinning down the cause would have required reproducing it.',
  'lesson': 'A shared platform saves every team from building its own vessel, but it makes every platform change more expensive: an '
            'undocumented change can break the next group’s test. Configuration notes and interface checks were part of delivering usable '
            'hardware.\n'
            '\n'
            'I built and presented a proof of concept at demo day, and the dockside depth-sensor test on this page shows the platform in '
            'use.'},
 {'slug': 'aquaflow',
  'title': 'Autonomous Environmental Survey Vessel',
  'summary_html': '<p dir="auto">A team-built autonomous vessel for mapping nitrate, oxygen, pH and temperature in the Chesapeake Bay. I '
                  'worked on navigation, sensor integration and early models for predicting dead zones. It reached splash testing and '
                  'helped win a U.S. Coast Guard research grant.</p>',
  'summary': 'A team-built autonomous vessel for mapping nitrate, oxygen, pH and temperature in the Chesapeake Bay. I worked on '
             'navigation, sensor integration and early models for predicting dead zones. It reached splash testing and helped win a U.S. '
             'Coast Guard research grant.',
  'category': 'software-hardware',
  'tech': ['ardupilot', 'openplotter'],
  'duration': '2023–2024 · Assembly and testing',
  'thumb': {'url': 'https://framerusercontent.com/images/ClFiTZikjUrYYToXlnTlgJbVVis.webp',
            'alt': 'A team member checks equipment beside the solar panel on the survey vessel.'},
  'cover': {'url': 'https://framerusercontent.com/images/cuaqKm66iPwf5HwNgqTgrQhXpgY.webp',
            'alt': 'Dockside survey vessel test paired with the team’s original water-sampler drawing.'},
  'has_mockup': True,
  'preview': 'https://jaidenwin.com/project/aquaflow#project-mockup',
  'overview': 'Our team built an autonomous survey vessel to study water quality in the Chesapeake Bay. I worked on the ArduPilot and '
              'OpenPlotter navigation stack, instrument integration and early neural-network models for predicting nitrate and low-oxygen '
              'conditions. The boat reached splash testing, and the project helped secure a U.S. Coast Guard research grant.',
  'approach': 'A waypoint tells you where the boat went. To build a water-quality map, you also need to know which measurement belongs at '
              'that point. Our project review covered the navigation simulation, draft waypoint data formats and the mission computer’s '
              'motor controls.\n'
              '\n'
              'The software depended on the physical layout. The sampler, battery, solar panels and motors all had to fit on one '
              'inflatable hull, and we tested the sampling pump and tubing on the bench before taking it on the water.',
  'solution': 'Low oxygen is easy to miss at the surface. In our dead-zones research presentation, the circled example shows oxygen-poor '
              'water near the bottom under a better-oxygenated layer, so a surface reading can look healthy while the bottom is not. '
              'Sampling depth matters as much as location when you interpret a reading.\n'
              '\n'
              'We reached a splash test with radar. The next step in our plan was comparing the vessel’s readings against manual '
              'measurements, which says far more about the instruments than a successful navigation run.',
  'lesson': 'Using an existing navigation stack let us spend our time on the survey instead of autopilot code. We still had to define how '
            'waypoints, motor commands and sensor inputs fit together on our hardware.\n'
            '\n'
            'The early neural-network models were a starting point. End-to-end mapping and testing predictions on real survey data were '
            'next on the plan. We showed the vessel could get on the water; predictive accuracy was still an open question.'},
 {'slug': 'bizzbuzz',
  'title': 'Bitcoin Mining Rig',
  'summary_html': '<p dir="auto">A 32-GPU rig of NVIDIA RTX 3090s that I built in high school with my father and cousin and ran for five '
                  'years. It taught me power distribution, thermal planning and how to find failing GPUs under sustained load. I’m now '
                  'converting it into an AI compute cluster.</p>',
  'summary': 'A 32-GPU rig of NVIDIA RTX 3090s that I built in high school with my father and cousin and ran for five years. It taught me '
             'power distribution, thermal planning and how to find failing GPUs under sustained load. I’m now converting it into an AI '
             'compute cluster.',
  'category': 'digital-hardware',
  'tech': [],
  'duration': 'October 2020 – present',
  'thumb': {'url': 'https://framerusercontent.com/images/EQovRLtjmbGuyboBQjvFi7OPvr0.webp',
            'alt': 'RTX 3090 cards on the rig, lit with RGB'},
  'cover': {'url': 'https://framerusercontent.com/images/UAP2gmFvl0C9K4pQOXjBq74o9lU.webp',
            'alt': 'The rack in the workshop alongside a close view of the illuminated GPUs.'},
  'has_mockup': True,
  'preview': 'https://jaidenwin.com/project/bizzbuzz#project-mockup',
  'overview': 'In high school, my father, my cousin and I built and ran a rig with 32 NVIDIA RTX 3090 GPUs. I handled configuration, '
              'performance tuning, firmware updates and monitoring, and we ran it for five years. It paid back its initial cost over that '
              'time.',
  'approach': 'I treated the rig as 32 devices sharing power and cooling, not one machine. A setting that helped one card could push heat '
              'onto its neighbors, so we worked on spacing, airflow and load distribution. An electrician handled the household power '
              'installation.\n'
              '\n'
              'I monitored each card individually over time. A total hash rate tells you the rig is working, but it hides one weak card '
              'inside a big rack. Per-card data narrowed problems down to a few devices.',
  'solution': 'Heat and failing GPUs became recurring problems. A slowdown could be a bad card or the conditions around it. Watching which '
              'cards changed together told me more than retuning the whole rig every time output dipped.\n'
              '\n'
              'The open frame made every card easy to service, but it also meant spacing and room airflow decided how well the design held '
              'up under sustained load.',
  'lesson': 'Peak output on a short run was the wrong measure for a system meant to run for years. Energy cost, troubleshooting time and '
            'how easily a card could be swapped all decided whether more performance was worth it.\n'
            '\n'
            'What carries over to the AI cluster is the inventory, monitoring and maintenance practice for running many GPUs at once.'},
 {'slug': 'rally',
  'title': 'Rally',
  'summary_html': '<p dir="auto">An FPGA paddle controller for Pong that works over the internet. The game sends ball and paddle positions '
                  'through an SSH tunnel and a relay to a SystemVerilog controller, which replies with a bounded move over UART. Verified '
                  'in simulation; not yet run on a board.</p>',
  'summary': 'An FPGA paddle controller for Pong that works over the internet. The game sends ball and paddle positions through an SSH '
             'tunnel and a relay to a SystemVerilog controller, which replies with a bounded move over UART. Verified in simulation; not '
             'yet run on a board.',
  'category': 'software-hardware',
  'tech': ['systemverilog', 'python', 'uart'],
  'duration': 'September 2026',
  'thumb': {'url': 'https://framerusercontent.com/images/DHegTTnaAoCqhfNNXROPp3ozes.webp',
            'alt': 'UART request and reply waveform from the Rally board testbench.'},
  'cover': {'url': 'https://framerusercontent.com/images/DHegTTnaAoCqhfNNXROPp3ozes.webp',
            'alt': 'UART request and reply waveform from the Rally board testbench.'},
  'has_mockup': True,
  'preview': 'https://jaidenwin.com/project/rally#interactive-demo',
  'overview': 'Rally connects a Pong game to a paddle controller written in SystemVerilog. Python runs the game, the client and the relay. '
              'Each game frame, the controller receives a 10-byte snapshot of the game and returns one bounded paddle movement in a 7-byte '
              'reply.',
  'approach': 'I gave the game and the controller exactly one decision to exchange per frame. The game owns the ball, paddle and score; '
              'the RTL only returns a move. A two-pixel deadband keeps the paddle from hunting around its target, and an eight-pixel clamp '
              'bounds any single update.\n'
              '\n'
              'Keeping the interface that small gave me a reference point. I could run the same game state through a Python model and '
              'through the SystemVerilog controller, then compare the moves frame by frame.',
  'solution': 'A reply can be perfectly formed and still belong to an earlier frame. Every transaction carries a 16-bit sequence number '
              'and a CRC-8. The FPGA ignores a request with a bad CRC, and the host rejects any reply whose CRC or sequence doesn’t match. '
              'Either way the paddle gets zero movement, and a timeout closes the connection so a late reply can’t move the paddle during '
              'a later frame.\n'
              '\n'
              'Frame 22 shows this in the recording. The transaction is rejected, the ball keeps moving and the paddle holds still. At '
              'frame 23 the next valid reply is accepted and the paddle catches up.',
  'lesson': 'Waiting for one reply per frame makes every move traceable to a single frame. The cost is visible to the player: a slow '
            'connection lowers the update rate.\n'
            '\n'
            'The recorded run used compiled RTL with the client and relay on one machine. Over 1,000 frames it matched the direct run and '
            'rejected 43 deliberately corrupted requests. In RTL simulation, each 7-byte reply starts 7 clock cycles after the last '
            'request byte, with no output stalls, and the board-level UART testbench passes at the real 868-clock divisor. Timing on '
            'hardware and play across a real network still need their own measurements.'},
 {'slug': 'gnss-acquisition',
  'title': 'GNSS receiver acquisition',
  'summary_html': '<p dir="auto">Acquisition work for the SEDS@UMD FPGA GPS receiver, across the team’s gps-rtl, gps-model and fpga-utils '
                  'repositories. Acquisition finds which satellites are visible and where tracking should start.</p>',
  'summary': 'Acquisition work for the SEDS@UMD FPGA GPS receiver, across the team’s gps-rtl, gps-model and fpga-utils repositories. '
             'Acquisition finds which satellites are visible and where tracking should start.',
  'category': 'digital-hardware',
  'tech': ['spinalhdl', 'python', 'cocotb'],
  'duration': 'September 2026 · Receiver verification',
  'thumb': {'url': 'https://framerusercontent.com/images/fyfPzUMSkETHXXhdbNsk57zLw.webp',
            'alt': 'Acquisition correlation surface from the SEDS gps-model with one peak for SV 26.'},
  'cover': {'url': 'https://framerusercontent.com/images/fyfPzUMSkETHXXhdbNsk57zLw.webp',
            'alt': 'Acquisition correlation surface from the SEDS gps-model with one peak for SV 26.'},
  'has_mockup': True,
  'preview': 'https://jaidenwin.com/project/gnss-acquisition#interactive-demo',
  'overview': 'I contribute to the SEDS@UMD GPS receiver. Acquisition is the first stage: it searches a noisy block of samples for each '
              'satellite’s spreading code and estimates its code phase and Doppler shift so tracking knows where to start. My work covers '
              'code-phase and timestamp handling across the Python model and the RTL. The core is board-neutral, with two development '
              'targets: a Basys 3 with a MAX2769 front end over UART, and a Kintex-7 board over Ethernet.',
  'approach': 'The receiver searches two dimensions at once. Even with the right satellite code, the code can start at any of 2,600 sample '
              'offsets, and Doppler shifts the received frequency. The Python model runs a parallel code-phase search: one FFT correlation '
              'tests every offset at once, repeated for each Doppler bin.\n'
              '\n'
              'I used the model as the reference for the digital design. The acquisition core has its own result interface, separate from '
              'the board-specific logic that brings samples in and reads results back out.',
  'solution': 'A code phase only means something together with its sample rate and block length. In the notebook run, the input is sampled '
              'at 2.6 MHz, so one 1 ms code period is 2,600 samples, and satellite 26 sits at offset 1,186 with zero Doppler. Carry the '
              '1,186 into a pipeline with a different sample rate and it points to the wrong place.\n'
              '\n'
              'Code-phase and timestamp handling were where the real debugging happened. Comparing model and RTL outputs gives the team a '
              'checkpoint to catch an offset error before it reaches tracking.',
  'lesson': 'Finer frequency bins cost computation. In this saved run, a 4,096-point search put bins about 635 Hz apart, and that spacing '
            'set the resolution of every Doppler estimate in the run.\n'
            '\n'
            'The model detected nine satellites in the simulated block, each with a code phase, Doppler estimate and SNR. A position fix '
            'still needs tracking and navigation-message decoding; this project covers the acquisition stage.'},
 {'slug': 'feedguard',
  'title': 'FeedGuard',
  'summary_html': '<p dir="auto">A SystemVerilog validator for market-data packets. It checks the packet envelope first, then decides '
                  'which messages are new. Gaps, duplicates, overlaps and malformed packets each get an explicit outcome, verified against '
                  'a Python reference.</p>',
  'summary': 'A SystemVerilog validator for market-data packets. It checks the packet envelope first, then decides which messages are new. '
             'Gaps, duplicates, overlaps and malformed packets each get an explicit outcome, verified against a Python reference.',
  'category': 'digital-hardware',
  'tech': ['systemverilog', 'xilinx-vivado', 'cocotb'],
  'duration': 'September 2026',
  'thumb': {'url': 'https://framerusercontent.com/images/2hlFygbamBVGtyGWjaRib6nEqvc.webp',
            'alt': 'Simulation waveform from the FeedGuard testbench in Icarus Verilog.'},
  'cover': {'url': 'https://framerusercontent.com/images/2hlFygbamBVGtyGWjaRib6nEqvc.webp',
            'alt': 'Simulation waveform from the FeedGuard testbench in Icarus Verilog.'},
  'has_mockup': True,
  'preview': 'https://jaidenwin.com/project/feedguard#interactive-demo',
  'overview': 'FeedGuard is a streaming SystemVerilog validator for market-data messages, starting at the UDP application payload. For '
              'every packet it answers two questions for the downstream consumer: is the whole packet well formed, and which of its '
              'messages are new? I wrote the Python reference model, the RTL, and the testbenches that compare them.',
  'approach': 'I split the design into two modules. The envelope checker confirms that the declared message count and every message length '
              'fit inside the packet. Only then does the sequence guard compare the packet’s ID range with the next expected ID and report '
              'how many messages to skip and how many to take. It consumes one byte per clock, and the classification is ready one cycle '
              'after the final byte.\n'
              '\n'
              'The order matters. An early message can look valid even when the last one runs past the end of the packet. If the guard '
              'advanced on that first message, the consumer would believe it had data it never received.',
  'solution': 'Out-of-order data forced a second decision. In the recorded trace, the guard is waiting for 103 when a packet starting at '
              '106 arrives. Accepting it would silently skip three messages, so the guard reports a gap and holds at 103. Once 103–105 '
              'arrive, it advances and accepts 106 onward.\n'
              '\n'
              'An overlap needs a different answer. Packet seven carries one message the consumer already has and two it doesn’t. Dropping '
              'the packet would lose data, and replaying it would double-count, so the guard reports one to skip and two to take.',
  'lesson': 'Holding state makes a gap visible, but buffering and recovery stay with the caller. I kept that boundary explicit so the '
            'exact same sequence rules could be checked in Python and in RTL.\n'
            '\n'
            'The regression runs 410 envelope vectors, 1,013 sequence vectors and 438 full packet streams through the connected design in '
            'Icarus Verilog, including a consumer that stalls the output and a reset in the middle of a packet. All pass. Generic Yosys '
            'synthesis passes for every module; it has not run on an FPGA board yet.'},
 {'slug': 'seds-avionics',
  'title': 'SEDS@UMD · SATFAB Avionics',
  'summary_html': '<p dir="auto">I lead avionics for SEDS@UMD’s balloon payload: motherboard layout fixes, flight-logger firmware, and '
                  'FPGA and Python fixes for our GPS receiver.</p>',
  'summary': 'I lead avionics for SEDS@UMD’s balloon payload: motherboard layout fixes, flight-logger firmware, and FPGA and Python fixes '
             'for our GPS receiver.',
  'category': 'software-hardware',
  'tech': ['python', 'c-cpp', 'i2c'],
  'duration': 'August 2026 – present',
  'thumb': {'url': 'https://framerusercontent.com/images/jFEUFA9OCl2LZ1qAXn2mvREXY.webp',
            'alt': 'KiCad render of the SATFAB balloon payload motherboard.'},
  'cover': {'url': 'https://framerusercontent.com/images/Xvk8cGcnD0WsBV0tZkhZ9z255E.webp',
            'alt': 'Component and reverse CAD views of the team’s balloon payload motherboard, reproduced from slide 10 of the Fall 2026 '
                   'design review.'},
  'has_mockup': True,
  'preview': 'https://jaiden-avionics-field-guide-2026.jaidenwin.chatgpt.site/',
  'overview': 'Our balloon payload has to tell us what every sensor read, even if the next read fails or the logger loses power. I worked '
              'with the SATFAB team on the motherboard layout and wrote the logger firmware. I also work on the team’s FPGA GPS receiver '
              'and its Python reference model. Both come down to the same question: can I trace a surprising output back to the sample '
              'that produced it?',
  'approach': 'On the motherboard, I reviewed the KiCad layout and corrected connector footprints, silkscreen labels and trace-to-via '
              'alignment. After each round of edits I compared the netlist and reran the design-rule checks. The CAD views above are the '
              'revision we presented at the October design review.\n'
              '\n'
              'The firmware gathers sensor readings into a one-second record and saves it to flash, and a Python decoder lets a teammate '
              'inspect the bytes after a run. Sensors update at different rates, so readings in the same record can have different ages. '
              'The public field guide walks a new member through that with a simulated logger.',
  'solution': 'Two bugs were convincing because they still produced numbers. In the Python GPS model, a zero-frequency input showed up '
              'about 62 Hz away from zero. I corrected the frequency-bin labels and confirmed the fix with a synthetic input at a known '
              'offset.\n'
              '\n'
              'In the FPGA receiver, a processing stage could pause while serial samples kept arriving. I changed how the acquisition '
              'window keeps its samples and added tests for a pause, a held result and recovery after overflow. I also made the test '
              'runner reject runs that were missing, empty or skipped, since those had been reporting success.',
  'lesson': 'The Python model gave me known inputs and expected outputs; the RTL tests let me pause the stream at an exact cycle and check '
            'those expectations still hold. I also fixed our simulation utilities so signed I/Q samples keep their bit pattern when stored '
            'as unsigned 16-bit words.\n'
            '\n'
            'Across macOS and Linux, 31 RTL simulation cases pass and four historical-recording cases are skipped, and the Python receiver '
            'suite passes 28 test methods. That covers the modeled signal path. Receiver measurements on hardware and balloon flight data '
            'are still to come.'},
 {'slug': 'erinys',
  'title': 'Erinys · MCP Tool Integrations',
  'summary_html': '<p dir="auto">As a founding engineer at Erinys, I built Model Context Protocol tool integrations. The example on this '
                  'page walks through one MCP tool call: the definition, a match and a miss.</p>',
  'summary': 'As a founding engineer at Erinys, I built Model Context Protocol tool integrations. The example on this page walks through '
             'one MCP tool call: the definition, a match and a miss.',
  'category': 'software',
  'tech': ['model-context-protocol'],
  'duration': 'January – June 2026',
  'thumb': {'url': 'https://framerusercontent.com/images/51GYkzhwkPIej56eTvtA8PunCA.webp',
            'alt': 'Jaiden with the Erinys team outside Y Combinator in San Francisco.'},
  'cover': {'url': 'https://framerusercontent.com/images/B9SSDiKqTSaFNoL2mOQshhdyo.webp',
            'alt': 'Jaiden with the Erinys team outside Y Combinator in San Francisco.'},
  'has_mockup': True,
  'preview': 'https://jaidenwin.com/project/erinys#project-mockup',
  'overview': 'At Erinys I focused on connecting tools to AI systems through the Model Context Protocol (MCP). For this page I built a '
              'small example with a fictional document catalog: it shows exactly what the client sends and what comes back.',
  'approach': 'The tool takes one input, document_id. Its definition gives the client a name, a description and a JSON schema for that '
              'input. The client wraps the input in a tools/call request, and the response carries the same request ID, so one call can be '
              'followed from input to result.',
  'solution': 'A perfectly valid request can still ask for a document that doesn’t exist. Compare the sample-07 and sample-99 calls above: '
              'both IDs are valid strings. The first returns the intake checklist. The second returns isError: true with a message naming '
              'the missing ID, so the model can recover instead of guessing.',
  'lesson': 'I used exact IDs because the outcome is easy to check. Searching by title would need a rule for choosing between similar '
            'titles. Exact lookup keeps the example small enough to inspect end to end. The company site shows what Erinys builds today.'},
 {'slug': '797f-auger',
  'title': 'Wabtec · 797F Auger Drill Attachment',
  'summary_html': '<p dir="auto">Could a 797F haul truck load its own bed? I designed the auger attachment in SolidWorks and ran the '
                  'stress simulations. Our four-person team built a tabletop prototype and measured how much extra road the truck needed '
                  'to turn.</p>',
  'summary': 'Could a 797F haul truck load its own bed? I designed the auger attachment in SolidWorks and ran the stress simulations. Our '
             'four-person team built a tabletop prototype and measured how much extra road the truck needed to turn.',
  'category': 'mechanical-design',
  'tech': ['solidworks'],
  'duration': 'January – April 2024',
  'thumb': {'url': 'https://framerusercontent.com/images/ODGgK9xa9uVYnJhmilJKWbOFRY.webp',
            'alt': 'The team’s physical 797F model beside Jaiden’s CAD view of the helical auger.'},
  'cover': {'url': 'https://framerusercontent.com/images/EQoOmIEuvSibiPttbJVcF13NY.webp',
            'alt': 'A blue auger sits inside a green guard beside a short conveyor and a wooden model truck.'},
  'has_mockup': True,
  'preview': 'https://framerusercontent.com/assets/T3zoxrjgXtMh3fJ2cUwW15GMWdA.pdf',
  'overview': 'A haul truck sits idle while an excavator digs and loads it. For a Wabtec-sponsored Penn State design project, we explored '
              'mounting an auger and conveyor on the truck itself. I owned the CAD design and the simulations. Abdullah Koro, Torki '
              'Alshatti, Hytham Alshaban and I made up the team.',
  'approach': 'I designed around the path the material takes. The auger lifts it, a guard at the top catches loose material, and an elbow '
              'turns it toward a short conveyor that carries it into the bed.\n'
              '\n'
              'The tabletop prototype made that handoff easy to check. In the photo, follow the blue screw into the green elbow, then '
              'across the gray rollers into the wooden bed.',
  'solution': 'The attachment widened the truck’s footprint, so we had to know whether it could still follow a curved mine road. We built '
              'a 1:500 model and marked a 30-degree bend on cardboard.\n'
              '\n'
              'At that bend, the model crossed the edge of the road. Scaled back up, it needed 4.2 extra feet of road width. That number '
              'is specific to the turn we tested; a real site would need its own clearance check.',
  'lesson': 'I compared aluminum, steel and cast iron in simulation, and cast iron handled the highest load. The SolidWorks plot shows '
            'stress concentrating on the helix, with a peak von Mises stress of about 27.2 MPa.\n'
            '\n'
            'A static study answers a narrower question than whether the attachment survives a shift in a mine. Repeated loading, abrasion '
            'and throughput into the bed would all need testing before estimating service life.'}]

RESUME = 'https://framerusercontent.com/assets/hTbyuTp9oFwZCHi6bJEUVQ4dC0.pdf'

