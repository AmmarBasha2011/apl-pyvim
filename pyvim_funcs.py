"""مولّد تلقائياً — مكتبة pyvim لـ APL.

مكتبة pyvim للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyvim، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYVIM_FUNCS = {
    "بيفيم_رك_ملف_شغّل_رك_ملف": "pyvim.rc_file.run_rc_file",
    "بيفيم_ريبورتينج_ريبورت": "pyvim.reporting.report",
    "بيفيم_ريبورتينج_ريبورت_بيفلاكيس": "pyvim.reporting.report_pyflakes",
    "بيفيم_ريبورتينج_ريبورتير_خطأ": "pyvim.reporting.ReporterError",
    "بيفيم_ستيل_جلب_يديتور_ستيل_حسب_اسم": "pyvim.style.get_editor_style_by_name",
    "بيفيم_ستيل_جينيرات_بويلت_ين_ستيليس": "pyvim.style.generate_built_in_styles",
    "بيفيم_كوماندس_بريفيو_كوماند_بريفيوير": "pyvim.commands.preview.CommandPreviewer",
    "بيفيم_كوماندس_بريفيو_كوماند_بريفيوير_بريفيو": "pyvim.commands.preview.CommandPreviewer.preview",
    "بيفيم_كوماندس_بريفيو_كوماند_بريفيوير_ريستور": "pyvim.commands.preview.CommandPreviewer.restore",
    "بيفيم_كوماندس_بريفيو_كوماند_بريفيوير_ساف": "pyvim.commands.preview.CommandPreviewer.save",
    "بيفيم_كوماندس_كوماندس_استدعاء_كوماند_هاندلير": "pyvim.commands.commands.call_command_handler",
    "بيفيم_كوماندس_كوماندس_اكتب": "pyvim.commands.commands.write",
    "بيفيم_كوماندس_كوماندس_اكتب_اند_كويت": "pyvim.commands.commands.write_and_quit",
    "بيفيم_كوماندس_كوماندس_اكتب_اند_كويت_كل": "pyvim.commands.commands.write_and_quit_all",
    "بيفيم_كوماندس_كوماندس_باست_نمط": "pyvim.commands.commands.paste_mode",
    "بيفيم_كوماندس_كوماندس_باست_نمط_ليف": "pyvim.commands.commands.paste_mode_leave",
    "بيفيم_كوماندس_كوماندس_بود": "pyvim.commands.commands.pwd",
    "بيفيم_كوماندس_كوماندس_بوفير_أضف": "pyvim.commands.commands.buffer_add",
    "بيفيم_كوماندس_كوماندس_بوفير_قائمة": "pyvim.commands.commands.buffer_list",
    "بيفيم_كوماندس_كوماندس_بوفير_ويب": "pyvim.commands.commands.buffer_wipe",
    "بيفيم_كوماندس_كوماندس_بوفير_يديت": "pyvim.commands.commands.buffer_edit",
    "بيفيم_كوماندس_كوماندس_تاب_أغلق": "pyvim.commands.commands.tab_close",
    "بيفيم_كوماندس_كوماندس_تاب_إيقاف": "pyvim.commands.commands.tab_stop",
    "بيفيم_كوماندس_كوماندس_تاب_التالي": "pyvim.commands.commands.tab_next",
    "بيفيم_كوماندس_كوماندس_تاب_بريفياوس": "pyvim.commands.commands.tab_previous",
    "بيفيم_كوماندس_كوماندس_تاب_جديد": "pyvim.commands.commands.tab_new",
    "بيفيم_كوماندس_كوماندس_تاب_نو_يكسباند": "pyvim.commands.commands.tab_no_expand",
    "بيفيم_كوماندس_كوماندس_تاب_يكسباند": "pyvim.commands.commands.tab_expand",
    "بيفيم_كوماندس_كوماندس_جديد_بوفير": "pyvim.commands.commands.new_buffer",
    "بيفيم_كوماندس_كوماندس_جديد_فيرتيكال_بوفير": "pyvim.commands.commands.new_vertical_buffer",
    "بيفيم_كوماندس_كوماندس_جلب_كوماندس": "pyvim.commands.commands.get_commands",
    "بيفيم_كوماندس_كوماندس_جلب_كوماندس_تاكينج_لوكاتيونس": "pyvim.commands.commands.get_commands_taking_locations",
    "بيفيم_كوماندس_كوماندس_جيدي_ديسابل": "pyvim.commands.commands.jedi_disable",
    "بيفيم_كوماندس_كوماندس_جيدي_ينابل": "pyvim.commands.commands.jedi_enable",
    "بيفيم_كوماندس_كوماندس_ديسابل_بريكيندينت": "pyvim.commands.commands.disable_breakindent",
    "بيفيم_كوماندس_كوماندس_ديسابل_تيلديوب": "pyvim.commands.commands.disable_tildeop",
    "بيفيم_كوماندس_كوماندس_ديسابل_كورسوركولومن": "pyvim.commands.commands.disable_cursorcolumn",
    "بيفيم_كوماندس_كوماندس_ديسابل_كورسورلين": "pyvim.commands.commands.disable_cursorline",
    "بيفيم_كوماندس_كوماندس_ديسابل_ماوس": "pyvim.commands.commands.disable_mouse",
    "بيفيم_كوماندس_كوماندس_ديسابل_وراب": "pyvim.commands.commands.disable_wrap",
    "بيفيم_كوماندس_كوماندس_رولير_شو": "pyvim.commands.commands.ruler_show",
    "بيفيم_كوماندس_كوماندس_رولير_هيد": "pyvim.commands.commands.ruler_hide",
    "بيفيم_كوماندس_كوماندس_ريلاتيف_رقم": "pyvim.commands.commands.relative_number",
    "بيفيم_كوماندس_كوماندس_سطر_أرقام_شو": "pyvim.commands.commands.line_numbers_show",
    "بيفيم_كوماندس_كوماندس_سطر_أرقام_هيد": "pyvim.commands.commands.line_numbers_hide",
    "بيفيم_كوماندس_كوماندس_سوبستيتوت": "pyvim.commands.commands.substitute",
    "بيفيم_كوماندس_كوماندس_سيرتش_نو_هيغليغت": "pyvim.commands.commands.search_no_highlight",
    "بيفيم_كوماندس_كوماندس_سيرتش_هيغليغت": "pyvim.commands.commands.search_highlight",
    "بيفيم_كوماندس_كوماندس_سيرتش_يجنوريكاس": "pyvim.commands.commands.search_ignorecase",
    "بيفيم_كوماندس_كوماندس_سيرك_نو_يجنوريكاس": "pyvim.commands.commands.searc_no_ignorecase",
    "بيفيم_كوماندس_كوماندس_ضبط_سكرول_وفسيت": "pyvim.commands.commands.set_scroll_offset",
    "بيفيم_كوماندس_كوماندس_ضبط_كمد": "pyvim.commands.commands.set_cmd",
    "بيفيم_كوماندس_كوماندس_ضبط_كوماند_يكسيكوت": "pyvim.commands.commands.set_command_execute",
    "بيفيم_كوماندس_كوماندس_فقط": "pyvim.commands.commands.only",
    "بيفيم_كوماندس_كوماندس_فيرتيكال_قسّم": "pyvim.commands.commands.vertical_split",
    "بيفيم_كوماندس_كوماندس_كمد": "pyvim.commands.commands.cmd",
    "بيفيم_كوماندس_كوماندس_كولور_ستشيم": "pyvim.commands.commands.color_scheme",
    "بيفيم_كوماندس_كوماندس_كويت": "pyvim.commands.commands.quit",
    "بيفيم_كوماندس_كوماندس_كويت_كل": "pyvim.commands.commands.quit_all",
    "بيفيم_كوماندس_كوماندس_كويت_نونزيرو": "pyvim.commands.commands.quit_nonzero",
    "بيفيم_كوماندس_كوماندس_لوكاتيون_كمد": "pyvim.commands.commands.location_cmd",
    "بيفيم_كوماندس_كوماندس_نو_ريلاتيف_رقم": "pyvim.commands.commands.no_relative_number",
    "بيفيم_كوماندس_كوماندس_هوريزونتال_قسّم": "pyvim.commands.commands.horizontal_split",
    "بيفيم_كوماندس_كوماندس_هيد": "pyvim.commands.commands.hide",
    "بيفيم_كوماندس_كوماندس_هيلب": "pyvim.commands.commands.help",
    "بيفيم_كوماندس_كوماندس_ونبرينتابل_شو": "pyvim.commands.commands.unprintable_show",
    "بيفيم_كوماندس_كوماندس_ونبرينتابل_هيد": "pyvim.commands.commands.unprintable_hide",
    "بيفيم_كوماندس_كوماندس_ويلد_مينو_شو": "pyvim.commands.commands.wild_menu_show",
    "بيفيم_كوماندس_كوماندس_ويلد_مينو_هيد": "pyvim.commands.commands.wild_menu_hide",
    "بيفيم_كوماندس_كوماندس_يملك_كوماند_هاندلير": "pyvim.commands.commands.has_command_handler",
    "بيفيم_كوماندس_كوماندس_ينابل_بريكيندينت": "pyvim.commands.commands.enable_breakindent",
    "بيفيم_كوماندس_كوماندس_ينابل_تيلديوب": "pyvim.commands.commands.enable_tildeop",
    "بيفيم_كوماندس_كوماندس_ينابل_كورسوركولومن": "pyvim.commands.commands.enable_cursorcolumn",
    "بيفيم_كوماندس_كوماندس_ينابل_كورسورلين": "pyvim.commands.commands.enable_cursorline",
    "بيفيم_كوماندس_كوماندس_ينابل_ماوس": "pyvim.commands.commands.enable_mouse",
    "بيفيم_كوماندس_كوماندس_ينابل_وراب": "pyvim.commands.commands.enable_wrap",
    "بيفيم_كوماندس_كوماندس_ينكسيرتش_ديسابل": "pyvim.commands.commands.incsearch_disable",
    "بيفيم_كوماندس_كوماندس_ينكسيرتش_ينابل": "pyvim.commands.commands.incsearch_enable",
    "بيفيم_كوماندس_كومبليتير_إنشاء_كوماند_كومبليتير": "pyvim.commands.completer.create_command_completer",
    "بيفيم_كوماندس_كومبليتير_بوفير_اسم_كومبليتير": "pyvim.commands.completer.BufferNameCompleter",
    "بيفيم_كوماندس_كومبليتير_بوفير_اسم_كومبليتير_جلب_كومبليتيونس": "pyvim.commands.completer.BufferNameCompleter.get_completions",
    "بيفيم_كوماندس_كومبليتير_كولور_ستشيم_كومبليتير": "pyvim.commands.completer.ColorSchemeCompleter",
    "بيفيم_كوماندس_كومبليتير_كولور_ستشيم_كومبليتير_جلب_كومبليتيونس": "pyvim.commands.completer.ColorSchemeCompleter.get_completions",
    "بيفيم_كوماندس_ليكسير_إنشاء_كوماند_ليكسير": "pyvim.commands.lexer.create_command_lexer",
    "بيفيم_كوماندس_هاندلير_هاندل_كوماند": "pyvim.commands.handler.handle_command",
    "بيفيم_كومبليتيون_دوكومينت_كلمات_كومبليتير": "pyvim.completion.DocumentWordsCompleter",
    "بيفيم_كومبليتيون_دوكومينت_كلمات_كومبليتير_جلب_كومبليتيونس": "pyvim.completion.DocumentWordsCompleter.get_completions",
    "بيفيم_كومبليتيون_دوكومينت_كومبليتير": "pyvim.completion.DocumentCompleter",
    "بيفيم_كومبليتيون_دوكومينت_كومبليتير_جلب_كومبليتيونس": "pyvim.completion.DocumentCompleter.get_completions",
    "بيفيم_لياوت_بوفير_قائمة_وفيرلي": "pyvim.layout.BufferListOverlay",
    "بيفيم_لياوت_بيفيم_سكرول_وفسيتس": "pyvim.layout.PyvimScrollOffsets",
    "بيفيم_لياوت_تابس_تولبار": "pyvim.layout.TabsToolbar",
    "بيفيم_لياوت_تابس_كونترول": "pyvim.layout.TabsControl",
    "بيفيم_لياوت_جلب_تيرمينال_تيتل": "pyvim.layout.get_terminal_title",
    "بيفيم_لياوت_ريبورت_ميساج_تولبار": "pyvim.layout.ReportMessageToolbar",
    "بيفيم_لياوت_ريبورتينج_بروسيسور": "pyvim.layout.ReportingProcessor",
    "بيفيم_لياوت_ريبورتينج_بروسيسور_ابلي_ترانسفورماتيون": "pyvim.layout.ReportingProcessor.apply_transformation",
    "بيفيم_لياوت_سيمبل_ارج_تولبار": "pyvim.layout.SimpleArgToolbar",
    "بيفيم_لياوت_كوماند_سطر": "pyvim.layout.CommandLine",
    "بيفيم_لياوت_ميساج_تولبار_بار": "pyvim.layout.MessageToolbarBar",
    "بيفيم_لياوت_نافذة_ستاتوس_بار": "pyvim.layout.WindowStatusBar",
    "بيفيم_لياوت_نافذة_ستاتوس_بار_رولير": "pyvim.layout.WindowStatusBarRuler",
    "بيفيم_لياوت_ويلكوم_ميساج_نافذة": "pyvim.layout.WelcomeMessageWindow",
    "بيفيم_لياوت_يديتور_لياوت": "pyvim.layout.EditorLayout",
    "بيفيم_لياوت_يديتور_لياوت_جلب_فيرتيكال_بوردير_حرف": "pyvim.layout.EditorLayout.get_vertical_border_char",
    "بيفيم_لياوت_يديتور_لياوت_حدّث": "pyvim.layout.EditorLayout.update",
    "بيفيم_ليكسير_دوكومينت_ليكسير": "pyvim.lexer.DocumentLexer",
    "بيفيم_ليكسير_دوكومينت_ليكسير_ليكس_دوكومينت": "pyvim.lexer.DocumentLexer.lex_document",
    "بيفيم_ليكسير_ديريكتوري_ليستينج_ليكسير": "pyvim.lexer.DirectoryListingLexer",
    "بيفيم_مفتاح_بيندينجس_إنشاء_مفتاح_بيندينجس": "pyvim.key_bindings.create_key_bindings",
    "بيفيم_نافذة_ارانجيمينت_H_قسّم": "pyvim.window_arrangement.HSplit",
    "بيفيم_نافذة_ارانجيمينت_V_قسّم": "pyvim.window_arrangement.VSplit",
    "بيفيم_نافذة_ارانجيمينت_افتح_بوفير_معلومات": "pyvim.window_arrangement.OpenBufferInfo",
    "بيفيم_نافذة_ارانجيمينت_تاب_باج": "pyvim.window_arrangement.TabPage",
    "بيفيم_نافذة_ارانجيمينت_تاب_باج_أغلق_اكتيف_نافذة": "pyvim.window_arrangement.TabPage.close_active_window",
    "بيفيم_نافذة_ارانجيمينت_تاب_باج_أغلق_يديتور_بوفير": "pyvim.window_arrangement.TabPage.close_editor_buffer",
    "بيفيم_نافذة_ارانجيمينت_تاب_باج_دورة_فوكوس": "pyvim.window_arrangement.TabPage.cycle_focus",
    "بيفيم_نافذة_ارانجيمينت_تاب_باج_شو_يديتور_بوفير": "pyvim.window_arrangement.TabPage.show_editor_buffer",
    "بيفيم_نافذة_ارانجيمينت_تاب_باج_فسبليت": "pyvim.window_arrangement.TabPage.vsplit",
    "بيفيم_نافذة_ارانجيمينت_تاب_باج_فيسيبل_يديتور_بوفيرس": "pyvim.window_arrangement.TabPage.visible_editor_buffers",
    "بيفيم_نافذة_ارانجيمينت_تاب_باج_نافذة_عدد": "pyvim.window_arrangement.TabPage.window_count",
    "بيفيم_نافذة_ارانجيمينت_تاب_باج_نوافذ": "pyvim.window_arrangement.TabPage.windows",
    "بيفيم_نافذة_ارانجيمينت_تاب_باج_هسبليت": "pyvim.window_arrangement.TabPage.hsplit",
    "بيفيم_نافذة_ارانجيمينت_نافذة": "pyvim.window_arrangement.Window",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت": "pyvim.window_arrangement.WindowArrangement",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_أغلق_بوفير": "pyvim.window_arrangement.WindowArrangement.close_buffer",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_أغلق_تاب": "pyvim.window_arrangement.WindowArrangement.close_tab",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_أغلق_نافذة": "pyvim.window_arrangement.WindowArrangement.close_window",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_إنشاء_تاب": "pyvim.window_arrangement.WindowArrangement.create_tab",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_افتح_بوفير": "pyvim.window_arrangement.WindowArrangement.open_buffer",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_جلب_يديتور_بوفير_فور_بوفير_اسم": "pyvim.window_arrangement.WindowArrangement.get_editor_buffer_for_buffer_name",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_جلب_يديتور_بوفير_فور_لوكاتيون": "pyvim.window_arrangement.WindowArrangement.get_editor_buffer_for_location",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_جو_إلى_التالي_بوفير": "pyvim.window_arrangement.WindowArrangement.go_to_next_buffer",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_جو_إلى_التالي_تاب": "pyvim.window_arrangement.WindowArrangement.go_to_next_tab",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_جو_إلى_بريفياوس_بوفير": "pyvim.window_arrangement.WindowArrangement.go_to_previous_buffer",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_جو_إلى_بريفياوس_تاب": "pyvim.window_arrangement.WindowArrangement.go_to_previous_tab",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_جو_إلى_بوفير": "pyvim.window_arrangement.WindowArrangement.go_to_buffer",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_دورة_فوكوس": "pyvim.window_arrangement.WindowArrangement.cycle_focus",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_شو_يديتور_بوفير": "pyvim.window_arrangement.WindowArrangement.show_editor_buffer",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_فسبليت": "pyvim.window_arrangement.WindowArrangement.vsplit",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_قائمة_افتح_بوفيرس": "pyvim.window_arrangement.WindowArrangement.list_open_buffers",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_كيب_فقط_كورينت_نافذة": "pyvim.window_arrangement.WindowArrangement.keep_only_current_window",
    "بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_هسبليت": "pyvim.window_arrangement.WindowArrangement.hsplit",
    "بيفيم_يديتور_بوفير_يديتور_بوفير": "pyvim.editor_buffer.EditorBuffer",
    "بيفيم_يديتور_بوفير_يديتور_بوفير_اكتب": "pyvim.editor_buffer.EditorBuffer.write",
    "بيفيم_يديتور_بوفير_يديتور_بوفير_جلب_ديسبلي_اسم": "pyvim.editor_buffer.EditorBuffer.get_display_name",
    "بيفيم_يديتور_بوفير_يديتور_بوفير_ريلود": "pyvim.editor_buffer.EditorBuffer.reload",
    "بيفيم_يديتور_بوفير_يديتور_بوفير_شغّل_ريبورتير": "pyvim.editor_buffer.EditorBuffer.run_reporter",
    "بيفيم_يديتور_يديتور": "pyvim.editor.Editor",
    "بيفيم_يديتور_يديتور_تزامن_ويث_برومبت_تولكيت": "pyvim.editor.Editor.sync_with_prompt_toolkit",
    "بيفيم_يديتور_يديتور_حمّل_ينيتيال_فيليس": "pyvim.editor.Editor.load_initial_files",
    "بيفيم_يديتور_يديتور_شغّل": "pyvim.editor.Editor.run",
    "بيفيم_يديتور_يديتور_شو_ميساج": "pyvim.editor.Editor.show_message",
    "بيفيم_يديتور_يديتور_شو_هيلب": "pyvim.editor.Editor.show_help",
    "بيفيم_يديتور_يديتور_ليف_كوماند_نمط": "pyvim.editor.Editor.leave_command_mode",
    "بيفيم_يديتور_يديتور_وس_كولورستشيم": "pyvim.editor.Editor.use_colorscheme",
    "بيفيم_يديتور_يديتور_ينتير_كوماند_نمط": "pyvim.editor.Editor.enter_command_mode",
    "بيفيم_ينتري_بوينتس_شغّل_بيفيم_شغّل": "pyvim.entry_points.run_pyvim.run",
    "بيفيم_يو_أساس_يديتور_IO": "pyvim.io.base.EditorIO",
    "بيفيم_يو_أساس_يديتور_IO_اقرأ": "pyvim.io.base.EditorIO.read",
    "بيفيم_يو_أساس_يديتور_IO_اكتب": "pyvim.io.base.EditorIO.write",
    "بيفيم_يو_أساس_يديتور_IO_كان_افتح_لوكاتيون": "pyvim.io.base.EditorIO.can_open_location",
    "بيفيم_يو_أساس_يديتور_IO_يسدير": "pyvim.io.base.EditorIO.isdir",
    "بيفيم_يو_أساس_يديتور_IO_يكسيستس": "pyvim.io.base.EditorIO.exists",
    "بيفيم_يو_باكيندس_G_اضمم_ملف_IO": "pyvim.io.backends.GZipFileIO",
    "بيفيم_يو_باكيندس_G_اضمم_ملف_IO_اقرأ": "pyvim.io.backends.GZipFileIO.read",
    "بيفيم_يو_باكيندس_G_اضمم_ملف_IO_اكتب": "pyvim.io.backends.GZipFileIO.write",
    "بيفيم_يو_باكيندس_G_اضمم_ملف_IO_كان_افتح_لوكاتيون": "pyvim.io.backends.GZipFileIO.can_open_location",
    "بيفيم_يو_باكيندس_G_اضمم_ملف_IO_يكسيستس": "pyvim.io.backends.GZipFileIO.exists",
    "بيفيم_يو_باكيندس_ديريكتوري_IO": "pyvim.io.backends.DirectoryIO",
    "بيفيم_يو_باكيندس_ديريكتوري_IO_اقرأ": "pyvim.io.backends.DirectoryIO.read",
    "بيفيم_يو_باكيندس_ديريكتوري_IO_اكتب": "pyvim.io.backends.DirectoryIO.write",
    "بيفيم_يو_باكيندس_ديريكتوري_IO_كان_افتح_لوكاتيون": "pyvim.io.backends.DirectoryIO.can_open_location",
    "بيفيم_يو_باكيندس_ديريكتوري_IO_يسدير": "pyvim.io.backends.DirectoryIO.isdir",
    "بيفيم_يو_باكيندس_ديريكتوري_IO_يكسيستس": "pyvim.io.backends.DirectoryIO.exists",
    "بيفيم_يو_باكيندس_ملف_IO": "pyvim.io.backends.FileIO",
    "بيفيم_يو_باكيندس_ملف_IO_اقرأ": "pyvim.io.backends.FileIO.read",
    "بيفيم_يو_باكيندس_ملف_IO_اكتب": "pyvim.io.backends.FileIO.write",
    "بيفيم_يو_باكيندس_ملف_IO_كان_افتح_لوكاتيون": "pyvim.io.backends.FileIO.can_open_location",
    "بيفيم_يو_باكيندس_ملف_IO_يكسيستس": "pyvim.io.backends.FileIO.exists",
    "بيفيم_يو_باكيندس_هتب_IO": "pyvim.io.backends.HttpIO",
    "بيفيم_يو_باكيندس_هتب_IO_اقرأ": "pyvim.io.backends.HttpIO.read",
    "بيفيم_يو_باكيندس_هتب_IO_اكتب": "pyvim.io.backends.HttpIO.write",
    "بيفيم_يو_باكيندس_هتب_IO_كان_افتح_لوكاتيون": "pyvim.io.backends.HttpIO.can_open_location",
    "بيفيم_يو_باكيندس_هتب_IO_يكسيستس": "pyvim.io.backends.HttpIO.exists",
}

PYVIM_CONSTS = {
    "بيفيم_ريبورتينج_WORD_تشاراكتيرس": "pyvim.reporting.WORD_CHARACTERS",
    "بيفيم_لياوت_تابستوب_DOT": "pyvim.layout.TABSTOP_DOT",
    "بيفيم_لياوت_ويلكوم_ميساج_WIDTH": "pyvim.layout.WELCOME_MESSAGE_WIDTH",
    "بيفيم_لياوت_ويلكوم_ميساج_هيغت": "pyvim.layout.WELCOME_MESSAGE_HEIGHT",
    "بيفيم_هيلب_HELP_TEXT": "pyvim.help.HELP_TEXT",
    "بيفيم_ويلكوم_ميساج_ويلكوم_ميساج_WIDTH": "pyvim.welcome_message.WELCOME_MESSAGE_WIDTH",
    "بيفيم_ويلكوم_ميساج_ويلكوم_ميساج_هيغت": "pyvim.welcome_message.WELCOME_MESSAGE_HEIGHT",
    "بيفيم_يديتور_HELP_TEXT": "pyvim.editor.HELP_TEXT",
    "بيفيم_يديتور_بوفير_PTK3": "pyvim.editor_buffer.PTK3",
}

IMPORT_MODULES = ['pyvim', 'pyvim.commands.commands', 'pyvim.commands.completer', 'pyvim.commands.handler', 'pyvim.commands.lexer', 'pyvim.commands.preview', 'pyvim.completion', 'pyvim.editor', 'pyvim.editor_buffer', 'pyvim.entry_points.run_pyvim', 'pyvim.help', 'pyvim.io.backends', 'pyvim.io.base', 'pyvim.key_bindings', 'pyvim.layout', 'pyvim.lexer', 'pyvim.rc_file', 'pyvim.reporting', 'pyvim.style', 'pyvim.welcome_message', 'pyvim.window_arrangement']
IMPORT_CHECK = r"(?<![\w.])(?:pyvim)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYVIM_HELP = [
    "# pyvim - مكتبة pyvim للغة APL",
]

_PYVIM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyvim_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYVIM_CONSTS:
        return PYVIM_CONSTS[word]
    if word in PYVIM_FUNCS:
        return PYVIM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYVIM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYVIM_TOKEN.sub(_pyvim_replace, text)
