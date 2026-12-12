"""Synthetic fixtures. No real paper, model result, institution or private slide."""
import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'skills/research-ppt/scripts'))
import workflow as w
import decktools as d
from argparse import Namespace


class WorkspaceTest(unittest.TestCase):
    current_design = False

    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(redirect_stdout(io.StringIO()))
        self.project = workspace(self.root, current_design=self.current_design)
        self.brief = self.project/'brief.json'
        self.plan = self.project/'design/slide_plan.json'
        self.profile = self.project/'design/style_profile.json'
        self.figures = self.project/'analysis/figure_manifest.json'

    def init_project(self, name, template=None, language='en'):
        project = self.root/name
        w.init(Namespace(project=project, source=[self.root/'synthetic_source.md'],
                         template=template, minutes=2, language=language, audience='researchers'))
        return project

    def save_confirmed_brief(self, brief):
        brief['intake_confirmation']['requirements'] = w.intake_requirements(brief)
        d.write(self.brief, brief)

    def fresh_review(self, args):
        target = self.project/'qa/fresh-review.json'
        w.review_init(Namespace(project=self.project, pptx=args.pptx, handoff=args.handoff,
                                render_report=args.render_report, out=target))
        return d.load(target)

    def gate_errors(self, args):
        self.assertEqual(w.gate(args), 1)
        return d.load(args.out)['errors']

    def handoff(self, run_id):
        w.handoff(Namespace(project=self.project, run_id=run_id))
        return self.project/'handoff'/run_id

    def assert_preflight_passes(self):
        report = w.preflight_report(self.project)
        self.assertEqual(report['status'], 'pass', report['errors'])

    def assert_preflight_fails(self, fragment=None):
        report = w.preflight_report(self.project)
        self.assertEqual(report['status'], 'fail')
        if fragment is not None:
            self.assertTrue(any(fragment in error for error in report['errors']), report['errors'])


def workspace(root: Path, *, current_design: bool=False) -> Path:
    """Legacy compatibility fixture by default; current_design exercises real defaults."""
    source=root/'synthetic_source.md'
    source.write_text('# Synthetic teaching source\nFor this fixture only: two plus three is five.\n')
    project=root/'talk'
    w.init(Namespace(project=project,source=[source],template=None,minutes=2,language='en',audience='researchers'))
    brief=d.load(project/'brief.json');brief['sources'][0]['version']='synthetic fixture v1'
    if not current_design:
        brief.pop('workflow_version');brief.pop('design_contract_version');brief.pop('design_mode')
        brief['style_intent']='Synthetic neutral style; no institution'
    brief['qa_time_included']=False
    # Fictional intake record for synthetic tests/examples, never actual user consent.
    brief['intake_confirmation']={'status':'confirmed',
                                  'user_response':'SYNTHETIC FIXTURE ONLY: fictional acceptance of these test requirements.',
                                  'requirements':w.intake_requirements(brief)}
    d.write(project/'brief.json',brief)
    d.write(project/'analysis/evidence.json',{'claims':[{'id':'C1','kind':'illustration','statement':'Synthetic arithmetic demonstration; not an empirical result.','source_ids':['S1'],'locator':'Synthetic source line 2','conditions':[],'limitations':['No scientific interpretation'],'review_status':'verified'}]})
    if current_design:
        style=d.load(project/'design/style_profile.json');style['review_status']='verified'
        style['section_navigation']['sections']=[{'id':'example','label':'Synthetic example'}]
    else:style={'name':'synthetic','review_status':'verified','basis':'Synthetic legacy fixture; no institution'}
    d.write(project/'design/style_profile.json',style)
    slides=[]
    for i in range(1,3):
        slides.append({'id':f'P{i:02d}','section':'Example','question':'What is the fixture checking?',
                       'topic':'Synthetic review fixture','evidence_ids':['C1'],
                       'primary_visual':{'type':'native_example','asset_ids':[],'description':'Native arithmetic example'},
                       'reading_order':['Read the synthetic label','Read the example'],
                       'on_slide_text':['Synthetic only'],'takeaway':'This is not paper evidence.',
                       'speaker_notes':'Synthetic notes for rendering and gate tests.','seconds':120 if i==1 else 30,'hidden':i==2})
    if current_design:
        import copy
        backup=copy.deepcopy(slides[1]);backup['id']='P03';slides.append(backup)
        slides[0].update(display_title='Synthetic research presentation',on_slide_text=['Synthetic teaching fixture; not empirical research.'],
                         question='What is this synthetic fixture?',topic='Synthetic title information',seconds=15,
                         primary_visual={'type':'information_cover','asset_ids':[],
                                         'description':'Title and supplied synthetic metadata only; no research background.'})
        slides[1].update(hidden=False,seconds=105)
        for slide in slides:
            slide.setdefault('display_title','Synthetic arithmetic teaching example')
            if slide['id']!='P01':slide['section_id']='example'
    plan={'slides':slides}
    if current_design:
        plan['coverage']=[{'topic':'Synthetic arithmetic','source_ids':['S1'],
                           'slide_ids':['P02'],'disposition':'main'}]
    d.write(project/'design/slide_plan.json',plan)
    return project


def add_badge(shapes, prs, ordinal):
    from pptx.oxml.xmlchemy import OxmlElement
    from uuid import uuid4
    shape=shapes.add_textbox(int(prs.slide_width*1172/1280), int(prs.slide_height*680/720),
                             int(prs.slide_width*52/1280), int(prs.slide_height*26/720))
    shape.name='slide-number'
    shape.text=str(ordinal)
    run=shape.text_frame.paragraphs[0].runs[0]._r
    field=OxmlElement('a:fld')
    field.set('type','slidenum')
    field.set('id','{'+str(uuid4())+'}')
    field.append(run.t)
    run.getparent().replace(run,field)
    return shape


def deck(project: Path) -> Path:
    from pptx import Presentation
    from pptx.util import Inches
    prs=Presentation()
    plan=d.load(project/'design/slide_plan.json')['slides']
    brief=d.load(project/'brief.json')
    for i,slide in enumerate(plan):
        sl=prs.slides.add_slide(prs.slide_layouts[6]);sl.shapes.add_textbox(Inches(1),Inches(1),Inches(7),Inches(1)).text=f'Synthetic fixture {i+1}: 2 + 3 = 5'
        if brief.get('design_mode')=='academic_navigator':
            add_badge(sl.shapes,prs,i+1)
        sl.notes_slide.notes_text_frame.text='Synthetic only; notes used for structural tests.'
        if slide['hidden']:sl._element.set('show','0')
    path=project/brief.get('output_files',{}).get('pptx','exports/synthetic.pptx')
    path.parent.mkdir(parents=True,exist_ok=True)
    prs.save(path);return path


def mock_review_fixture(project: Path) -> Namespace:
    """Deliberately fabricated UNIT-TEST records; never used as an actual deck approval."""
    from PIL import Image
    pptx=deck(project);w.handoff(Namespace(project=project,run_id='unit'))
    handoff=project/'handoff/unit';out=project/'qa/unit';(out/'pages').mkdir(parents=True)
    renders=[]
    slides=d.load(project/'design/slide_plan.json')['slides']
    count=len(slides)
    digest=d.sha256(pptx)
    for i in range(1,count+1):
        path=out/'pages'/f'page_{i:03d}.png';Image.new('RGB',(100,50),(255,255,255)).save(path)
        renders.append({'pdf_page':i,'file':path.name,'sha256':d.sha256(path)})
    render_report=out/'render_report.json'
    d.write(render_report,{'source_pptx_sha256':digest,'includes_hidden':True,'slide_mapping':list(range(1,count+1)),'renders':renders})
    brief=d.load(project/'brief.json')
    visible_report=None
    if 'workflow_version' in brief:
        if 'speaker_notes' in brief['deliverables']:
            (project/brief['output_files']['speaker_notes']).write_text('Synthetic UNIT TEST notes.')
        if 'pdf' in brief['deliverables']:
            import pypdfium2 as pdfium
            pdf=project/brief['output_files']['pdf']
            visible=[i for i,slide in enumerate(slides,1) if not slide['hidden']]
            with pdfium.PdfDocument.new() as doc:
                for _ in visible:doc.new_page(320,180).close()
                doc.save(str(pdf))
            visible_report=out/'visible.json'
            d.write(visible_report,{'source_pptx_sha256':digest,'includes_hidden':False,
                                    'slide_mapping':visible,'pdf_pages':len(visible),'pdf_sha256':d.sha256(pdf)})
    review=out/'review.json';w.review_init(Namespace(project=project,pptx=pptx,handoff=handoff,render_report=render_report,out=review))
    r=d.load(review);r['reviewer']='UNIT TEST - not a real reviewer';r['review_mode']='human'
    if 'workflow_version' in brief:r['audience_walkthrough']='Synthetic UNIT TEST walkthrough only.'
    for row in r['slides']:
        row.update({c:'pass' for c in w.CHECKS});row['comments']='Synthetic UNIT-TEST approval only.'
    d.write(review,r)
    audit=out/'audit.json';d.write(audit,d.audit_pptx(pptx,project/'design/slide_plan.json'))
    receipt=out/'receipt.json'
    d.write(receipt,{'status':'completed','backend_name':'synthetic_test_backend','backend_path':'test fixture','backend_revision':'fixture-1','commands_executed':['Synthetic test construction only'],'documents_read':['tests/helpers.py'],'handoff_manifest_sha256':d.sha256(handoff/'manifest.json'),'pptx_sha256':digest})
    return Namespace(project=project,pptx=pptx,handoff=handoff,render_report=render_report,
                     visible_render_report=visible_report,review=review,audit=audit,receipt=receipt,out=out/'gate.json')
