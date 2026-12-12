"""Synthetic communication-contract checks; no private deck or research claims."""
import copy
import unittest

from helpers import WorkspaceTest, w, d, mock_review_fixture


MISSING = object()


class CommunicationContractTests(WorkspaceTest):

    def add_contract(self, placement='notes'):
        contract={'version':1,'citation_placement':placement,
                  'rules':['Use a concise synthetic title.',
                           'Keep the synthetic-only qualification visible.']}
        style=d.load(self.profile)
        style['communication_contract']=contract;d.write(self.profile,style)
        plan=d.load(self.plan)
        for slide in plan['slides']:
            slide['display_title']='Synthetic illustration only'
        d.write(self.plan,plan)
        return contract

    def test_new_init_seeds_pending_generic_contract(self):
        project=self.init_project('new-talk')
        style=d.load(project/'design/style_profile.json')
        self.assertEqual(style['review_status'],'pending')
        contract=style['communication_contract']
        self.assertEqual(contract['version'],1)
        self.assertEqual(contract['citation_placement'],'compact_footer')
        self.assertEqual(w.communication_contract_errors(style),[])
        self.assertTrue(all(isinstance(rule,str) and rule.strip() for rule in contract['rules']))

    def test_legacy_style_and_review_remain_valid_without_display_titles(self):
        self.assertNotIn('communication_contract',d.load(self.profile))
        self.assertTrue(all('display_title' not in slide
                            for slide in d.load(self.plan)['slides']))
        self.assert_preflight_passes()
        args=mock_review_fixture(self.project)
        self.assertEqual(w.gate(args),0)
        for row in d.load(args.review)['slides']:
            for key in ['audience_copy','reference_match']:self.assertNotIn(key,row)
        self.assertEqual(w.CHECKS,['visual','facts','sources','notes','crop_completeness'])

    def test_valid_contract_citation_choices(self):
        self.add_contract()
        style=d.load(self.profile)
        for placement in ['compact_footer','notes','per_slide']:
            with self.subTest(placement=placement):
                style['communication_contract']['citation_placement']=placement;d.write(self.profile,style)
                if placement=='per_slide':
                    plan=d.load(self.plan)
                    for slide,choice in zip(plan['slides'],['compact_footer','notes']):
                        slide['citation_placement']=choice
                    d.write(self.plan,plan)
                self.assert_preflight_passes()

    def test_invalid_contracts_fail_preflight(self):
        valid=self.add_contract()
        invalid=[None,[], 'v1',{},
                 dict(valid,version=True),dict(valid,version='1'),dict(valid,version=2),
                 dict(valid,citation_placement='unsupported'),dict(valid,citation_placement=[]),
                 dict(valid,rules=[]),dict(valid,rules=None),dict(valid,rules='a rule'),
                 dict(valid,rules=[' ']),dict(valid,rules=['valid',7])]
        original=d.load(self.profile)
        for contract in invalid:
            with self.subTest(contract=contract):
                d.write(self.profile,dict(original,communication_contract=contract))
                self.assert_preflight_fails('communication_contract')

    def assert_invalid_backup(self, field, values, message):
        plan=d.load(self.plan)
        backup=plan['slides'][1]
        for value in values:
            with self.subTest(field=field,value=value):
                if value is MISSING:backup.pop(field,None)
                else:backup[field]=value
                d.write(self.plan,plan)
                report=w.preflight_report(self.project)
                self.assertEqual(report['status'],'fail')
                self.assertIn('P02: '+message,report['errors'])

    def test_v1_requires_explicit_display_title_including_backups(self):
        self.add_contract()
        self.assert_invalid_backup('display_title',[None,'',' ',7],
                                   'display_title missing (planning fields are not display copy)')

    def test_v1_requires_explicit_text_blocks_including_backups(self):
        self.add_contract()
        values=[MISSING,None,'Synthetic only',{},['Synthetic only',7],[' '],['']]
        self.assert_invalid_backup('on_slide_text',values,
            'on_slide_text must be an explicit list of nonempty strings (empty list allowed for visual-only slides)')
        plan=d.load(self.plan)
        plan['slides'][1]['on_slide_text']=[]
        d.write(self.plan,plan)
        self.assert_preflight_passes()

    def test_legacy_plan_can_omit_display_text_blocks(self):
        plan=d.load(self.plan)
        for slide in plan['slides']:slide.pop('on_slide_text')
        d.write(self.plan,plan)
        self.assert_preflight_passes()

    def test_per_slide_citations_require_concrete_placement_on_every_slide(self):
        self.add_contract('per_slide')
        plan=d.load(self.plan)
        plan['slides'][0]['citation_placement']='compact_footer'
        d.write(self.plan,plan)
        values=[MISSING,None,'','per_slide','somewhere',[],{},True]
        self.assert_invalid_backup('citation_placement',values,
            'per_slide citation policy requires citation_placement compact_footer or notes')

    def test_metrics_report_characters_without_density_approval(self):
        self.add_contract()
        plan=d.load(self.plan)
        plan['slides'][0]['display_title']='合成示例'
        plan['slides'][0]['on_slide_text']=['A','B','C','D','E']
        plan['slides'][1]['on_slide_text']=['Long synthetic text '*100]
        d.write(self.plan,plan)
        report=w.preflight_report(self.project)
        self.assertEqual(report['status'],'pass')
        self.assertEqual(report['warnings'],[])
        self.assertEqual(report['display_text_metrics'][0],
                         {'slide_id':'P01','title_characters':4,'total_characters':9,'text_block_count':5})
        self.assertEqual(report['display_text_metrics'][1]['text_block_count'],1)
        self.assertGreater(report['display_text_metrics'][1]['total_characters'],1000)
        self.assertIn('informational, not density approval',report['meaning'])

    def test_review_init_seeds_pending_communication_checks(self):
        self.add_contract();args=mock_review_fixture(self.project)
        review=self.fresh_review(args)
        self.assertFalse(review['reviewer'])
        for row in review['slides']:
            for check in w.CHECKS+['audience_copy','reference_match']:
                self.assertEqual(row[check],'pending')

    def test_gate_requires_communication_review_for_every_slide(self):
        self.add_contract();args=mock_review_fixture(self.project)
        # The existing fixture passes every legacy check, but performs no communication review.
        errors=self.gate_errors(args)
        self.assertTrue(any('audience_copy not passed' in error for error in errors))
        self.assertTrue(any('reference_match not passed' in error for error in errors))
        review=d.load(args.review)
        for row in review['slides']:
            row.update(audience_copy='pass',reference_match='pass')
        d.write(args.review,review)
        self.assertEqual(w.gate(args),0)
        for check in ['audience_copy','reference_match']:
            with self.subTest(check=check):
                incomplete=copy.deepcopy(review);incomplete['slides'][1].pop(check)
                d.write(args.review,incomplete)
                self.assertIn(f'Slide 2: {check} not passed',self.gate_errors(args))

    def test_handoff_carries_communication_contract_and_copy_boundary(self):
        contract=self.add_contract()
        handoff=self.handoff('communication')
        self.assertEqual(d.load(handoff/'design/style_profile.json')['communication_contract'],contract)
        self.assertEqual(d.load(handoff/'design/slide_plan.json')['slides'][0]['display_title'],
                         'Synthetic illustration only')
        text=(handoff/'handoff.md').read_text()
        for fragment in ['`display_title` and `on_slide_text` as the exact display copy',
                         'Layout, line breaks and mathematically equivalent typesetting may be adjusted',
                         'Changed wording requires updated preparation and a fresh handoff',
                         'not automatically visible text','"citation_placement": "notes"',
                         'even when bibliographic citations are placed in notes',
                         'audience_copy','reference_match',*contract['rules']]:
            self.assertIn(fragment,text)


if __name__=='__main__':unittest.main()
