"""2026-12-05 Tian 确认：干净首页、私密文件归入「私密文件」、同名冲突时识别完全重复。"""
import json
import os
import stat

from doc_selecter import ui_controller as ui
from doc_selecter.executor import identical_files
from doc_selecter.rules import PRIVATE_CATEGORY, classify_entry, is_sensitive_name
from tests.harness import SandboxTestCase


class PrivateRuleTests(SandboxTestCase):
    def category(self, name):
        c = classify_entry(name, stat.S_IFREG)
        return c.category if c.included else c.exclusion_code

    def test_token_next_to_chinese_is_ordinary_but_credential_names_stay_private(self):
        self.assertEqual(self.category('示例Token用量对比图-v2.png'), '图片截图')
        for name in ('github-token.txt', 'token.json', 'access_token', '令牌.txt'):
            self.assertEqual(self.category(name), PRIVATE_CATEGORY, name)

    def test_payment_exports_and_id_documents_are_private(self):
        for name in ('支付宝交易明细(示例).zip', '微信支付账单流水.zip',
                     '身份证正面.HEIC', '就业协议书.pdf', 'demo-recovery-codes.txt'):
            self.assertEqual(self.category(name), PRIVATE_CATEGORY, name)

    def test_hidden_temporary_links_and_dirs_with_private_names_stay_excluded(self):
        self.assertEqual(self.category('.password.txt'), 'EXCLUDED_SENSITIVE')
        self.assertEqual(self.category('密码.crdownload'), 'EXCLUDED_SENSITIVE')
        self.assertFalse(classify_entry('身份证', stat.S_IFDIR).included)
        self.assertFalse(classify_entry('身份证.pdf', stat.S_IFLNK).included)

    def test_old_plan_rules_are_reproduced_for_verification(self):
        # 旧计划（finer-subfolders r2 及更早）核验时仍按当时的词表。
        self.assertTrue(is_sensitive_name('示例Token看板.png', private_rules=False))
        self.assertFalse(is_sensitive_name('支付宝交易明细.zip', private_rules=False))
        self.assertEqual(classify_entry('支付宝交易明细.zip', stat.S_IFREG, private_rules=False).category, '压缩包')


class IdenticalFilesTests(SandboxTestCase):
    def test_bytes_equal_different_and_unknown(self):
        a = self.sandbox.add_file('a.pdf', b'SAME-CONTENT')
        b = self.sandbox.add_file('x/a.pdf', b'SAME-CONTENT')
        c = self.sandbox.add_file('y/a.pdf', b'SAME-CONTENS')
        d = self.sandbox.add_file('z/a.pdf', b'SHORT')
        self.assertIs(identical_files(str(a), str(b)), True)
        self.assertIs(identical_files(str(a), str(c)), False)
        self.assertIs(identical_files(str(a), str(d)), False)
        self.assertIsNone(identical_files(str(a), str(a)))
        self.assertIsNone(identical_files(str(a), str(self.sandbox.downloads / 'missing.pdf')))
        link = self.sandbox.add_symlink('link.pdf', str(b))
        self.assertIsNone(identical_files(str(a), str(link)))
        self.assertIsNone(identical_files(str(a), str(b), limit=4))
        self.assertEqual(a.read_bytes(), b'SAME-CONTENT')


class HomeAndResultTests(SandboxTestCase):
    def controller(self):
        c = ui.Controller(self.sandbox.settings)
        def cleanup():
            c.wait_idle(); c.close()
        self.addCleanup(cleanup)
        return c

    def test_launch_shows_home_then_preview_and_done_returns_home(self):
        self.sandbox.add_file('人工.pdf', b'A')
        self.sandbox.add_file('身份证正面.HEIC', b'PRIVATE')
        c = self.controller(); c.select_source(str(self.sandbox.downloads)); v = c.wait_idle()
        self.assertTrue(v['home'])
        self.assertEqual(v['home_counts']['文档资料'], 1)
        self.assertEqual(v['home_counts'][PRIVATE_CATEGORY], 1)
        c.preview(); v = c.wait_idle()
        self.assertFalse(v['home']); self.assertEqual(v['phase'], 'preview')
        c.organize(v['plan_hash'], True); v = c.wait_idle()
        self.assertEqual(v['phase'], 'done', v['error']); self.assertFalse(v['home'])
        self.assertIn('私密文件', v['banner']['description'])
        self.assertTrue((self.sandbox.downloads / '下载分类/私密文件/身份证正面.HEIC').is_file())
        c.go_home(); v = c.wait_idle()
        self.assertTrue(v['home']); self.assertEqual(sum(v['home_counts'].values()), 0)
        self.assertEqual(v['last_run']['moved'], 2); self.assertFalse(v['last_run']['needs_review'])
        self.assertTrue(v['can_undo'])
        c.undo(v['undo_token'], True); v = c.wait_idle()
        self.assertEqual(v['phase'], 'undone', v['error']); self.assertFalse(v['home'])
        self.assertTrue((self.sandbox.downloads / '身份证正面.HEIC').is_file())

    def test_relaunch_after_organize_opens_home_with_last_run_and_undo(self):
        self.sandbox.add_file('人工.pdf', b'A')
        c = self.controller(); c.select_source(str(self.sandbox.downloads)); c.wait_idle()
        c.preview(); v = c.wait_idle(); c.organize(v['plan_hash'], True); c.wait_idle()
        self.sandbox.add_file('新的.pdf', b'B')
        again = self.controller(); again.select_source(str(self.sandbox.downloads)); v = again.wait_idle()
        self.assertTrue(v['home']); self.assertEqual(v['home_counts']['文档资料'], 1)
        self.assertEqual(v['last_run']['moved'], 1); self.assertTrue(v['can_undo'])

    def test_private_names_never_reach_the_page_state(self):
        self.sandbox.add_file('示例公司_身份证正面_样例.HEIC', b'PRIVATE')
        self.sandbox.add_file('普通.pdf', b'A')
        c = self.controller(); c.select_source(str(self.sandbox.downloads)); c.wait_idle()
        c.preview(); v = c.wait_idle()
        private = [r for r in v['rows'] if r['private']]
        self.assertEqual(len(private), 1)
        self.assertEqual(private[0]['to'], '下载分类/私密文件')
        page = json.dumps([v, c.get_details()], ensure_ascii=False)
        self.assertNotIn('身份证正面_样例', page)

    def test_same_name_identical_content_is_labelled_duplicate(self):
        self.sandbox.add_file('下载分类/文档资料/PDF/录用通知.pdf', b'SAME')
        self.sandbox.add_file('下载分类/文档资料/PDF/说明.pdf', b'OLD')
        self.sandbox.add_file('录用通知.pdf', b'SAME')
        self.sandbox.add_file('说明.pdf', b'NEW')
        c = self.controller(); c.select_source(str(self.sandbox.downloads)); c.wait_idle()
        c.preview(); v = c.wait_idle()
        rows = {r['name']: r for r in v['rows']}
        self.assertEqual(rows['录用通知.pdf']['label'], '会跳过 · 完全重复')
        self.assertEqual(rows['说明.pdf']['label'], '会跳过 · 同名已存在')
        c.organize(v['plan_hash'], True); v = c.wait_idle()
        rows = {r['name']: r for r in v['rows']}
        self.assertTrue(rows['录用通知.pdf']['duplicate']); self.assertEqual(rows['录用通知.pdf']['label'], '完全重复 · 未移动')
        self.assertFalse(rows['说明.pdf']['duplicate'])
        self.assertIn('完全一样', v['banner']['description'])
        # 只比较、不删除：两份都还在。
        self.assertEqual((self.sandbox.downloads / '录用通知.pdf').read_bytes(), b'SAME')
        self.assertTrue(os.path.isfile(self.sandbox.downloads / '下载分类/文档资料/PDF/录用通知.pdf'))
