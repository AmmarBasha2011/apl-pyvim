Last updated: 2026-12-05

# مكتبة pyvim للغة APL

مكتبة pyvim للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyvim`.

## التثبيت

```
عمار مكتبة تحميل pyvim
```

أو من داخل مشروعك:

```apl
استورد pyvim
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyvim`، فلازم تكون متسطبة:

```
pip install pyvim
```

## الكلمات اللي بتضيفها

**194 عنصراً عربياً** (الدوال: 185، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيفيم_رك_ملف_شغّل_رك_ملف` | `pyvim.rc_file.run_rc_file` | دالة |
| `بيفيم_ريبورتينج_ريبورت` | `pyvim.reporting.report` | دالة |
| `بيفيم_ريبورتينج_ريبورت_بيفلاكيس` | `pyvim.reporting.report_pyflakes` | دالة |
| `بيفيم_ريبورتينج_ريبورتير_خطأ` | `pyvim.reporting.ReporterError` | دالة |
| `بيفيم_ستيل_جلب_يديتور_ستيل_حسب_اسم` | `pyvim.style.get_editor_style_by_name` | دالة |
| `بيفيم_ستيل_جينيرات_بويلت_ين_ستيليس` | `pyvim.style.generate_built_in_styles` | دالة |
| `بيفيم_كوماندس_بريفيو_كوماند_بريفيوير` | `pyvim.commands.preview.CommandPreviewer` | دالة |
| `بيفيم_كوماندس_بريفيو_كوماند_بريفيوير_بريفيو` | `pyvim.commands.preview.CommandPreviewer.preview` | دالة |
| `بيفيم_كوماندس_بريفيو_كوماند_بريفيوير_ريستور` | `pyvim.commands.preview.CommandPreviewer.restore` | دالة |
| `بيفيم_كوماندس_بريفيو_كوماند_بريفيوير_ساف` | `pyvim.commands.preview.CommandPreviewer.save` | دالة |
| `بيفيم_كوماندس_كوماندس_استدعاء_كوماند_هاندلير` | `pyvim.commands.commands.call_command_handler` | دالة |
| `بيفيم_كوماندس_كوماندس_اكتب` | `pyvim.commands.commands.write` | دالة |
| `بيفيم_كوماندس_كوماندس_اكتب_اند_كويت` | `pyvim.commands.commands.write_and_quit` | دالة |
| `بيفيم_كوماندس_كوماندس_اكتب_اند_كويت_كل` | `pyvim.commands.commands.write_and_quit_all` | دالة |
| `بيفيم_كوماندس_كوماندس_باست_نمط` | `pyvim.commands.commands.paste_mode` | دالة |
| `بيفيم_كوماندس_كوماندس_باست_نمط_ليف` | `pyvim.commands.commands.paste_mode_leave` | دالة |
| `بيفيم_كوماندس_كوماندس_بود` | `pyvim.commands.commands.pwd` | دالة |
| `بيفيم_كوماندس_كوماندس_بوفير_أضف` | `pyvim.commands.commands.buffer_add` | دالة |
| `بيفيم_كوماندس_كوماندس_بوفير_قائمة` | `pyvim.commands.commands.buffer_list` | دالة |
| `بيفيم_كوماندس_كوماندس_بوفير_ويب` | `pyvim.commands.commands.buffer_wipe` | دالة |
| `بيفيم_كوماندس_كوماندس_بوفير_يديت` | `pyvim.commands.commands.buffer_edit` | دالة |
| `بيفيم_كوماندس_كوماندس_تاب_أغلق` | `pyvim.commands.commands.tab_close` | دالة |
| `بيفيم_كوماندس_كوماندس_تاب_إيقاف` | `pyvim.commands.commands.tab_stop` | دالة |
| `بيفيم_كوماندس_كوماندس_تاب_التالي` | `pyvim.commands.commands.tab_next` | دالة |
| `بيفيم_كوماندس_كوماندس_تاب_بريفياوس` | `pyvim.commands.commands.tab_previous` | دالة |
| `بيفيم_كوماندس_كوماندس_تاب_جديد` | `pyvim.commands.commands.tab_new` | دالة |
| `بيفيم_كوماندس_كوماندس_تاب_نو_يكسباند` | `pyvim.commands.commands.tab_no_expand` | دالة |
| `بيفيم_كوماندس_كوماندس_تاب_يكسباند` | `pyvim.commands.commands.tab_expand` | دالة |
| `بيفيم_كوماندس_كوماندس_جديد_بوفير` | `pyvim.commands.commands.new_buffer` | دالة |
| `بيفيم_كوماندس_كوماندس_جديد_فيرتيكال_بوفير` | `pyvim.commands.commands.new_vertical_buffer` | دالة |
| `بيفيم_كوماندس_كوماندس_جلب_كوماندس` | `pyvim.commands.commands.get_commands` | دالة |
| `بيفيم_كوماندس_كوماندس_جلب_كوماندس_تاكينج_لوكاتيونس` | `pyvim.commands.commands.get_commands_taking_locations` | دالة |
| `بيفيم_كوماندس_كوماندس_جيدي_ديسابل` | `pyvim.commands.commands.jedi_disable` | دالة |
| `بيفيم_كوماندس_كوماندس_جيدي_ينابل` | `pyvim.commands.commands.jedi_enable` | دالة |
| `بيفيم_كوماندس_كوماندس_ديسابل_بريكيندينت` | `pyvim.commands.commands.disable_breakindent` | دالة |
| `بيفيم_كوماندس_كوماندس_ديسابل_تيلديوب` | `pyvim.commands.commands.disable_tildeop` | دالة |
| `بيفيم_كوماندس_كوماندس_ديسابل_كورسوركولومن` | `pyvim.commands.commands.disable_cursorcolumn` | دالة |
| `بيفيم_كوماندس_كوماندس_ديسابل_كورسورلين` | `pyvim.commands.commands.disable_cursorline` | دالة |
| `بيفيم_كوماندس_كوماندس_ديسابل_ماوس` | `pyvim.commands.commands.disable_mouse` | دالة |
| `بيفيم_كوماندس_كوماندس_ديسابل_وراب` | `pyvim.commands.commands.disable_wrap` | دالة |
| `بيفيم_كوماندس_كوماندس_رولير_شو` | `pyvim.commands.commands.ruler_show` | دالة |
| `بيفيم_كوماندس_كوماندس_رولير_هيد` | `pyvim.commands.commands.ruler_hide` | دالة |
| `بيفيم_كوماندس_كوماندس_ريلاتيف_رقم` | `pyvim.commands.commands.relative_number` | دالة |
| `بيفيم_كوماندس_كوماندس_سطر_أرقام_شو` | `pyvim.commands.commands.line_numbers_show` | دالة |
| `بيفيم_كوماندس_كوماندس_سطر_أرقام_هيد` | `pyvim.commands.commands.line_numbers_hide` | دالة |
| `بيفيم_كوماندس_كوماندس_سوبستيتوت` | `pyvim.commands.commands.substitute` | دالة |
| `بيفيم_كوماندس_كوماندس_سيرتش_نو_هيغليغت` | `pyvim.commands.commands.search_no_highlight` | دالة |
| `بيفيم_كوماندس_كوماندس_سيرتش_هيغليغت` | `pyvim.commands.commands.search_highlight` | دالة |
| `بيفيم_كوماندس_كوماندس_سيرتش_يجنوريكاس` | `pyvim.commands.commands.search_ignorecase` | دالة |
| `بيفيم_كوماندس_كوماندس_سيرك_نو_يجنوريكاس` | `pyvim.commands.commands.searc_no_ignorecase` | دالة |
| `بيفيم_كوماندس_كوماندس_ضبط_سكرول_وفسيت` | `pyvim.commands.commands.set_scroll_offset` | دالة |
| `بيفيم_كوماندس_كوماندس_ضبط_كمد` | `pyvim.commands.commands.set_cmd` | دالة |
| `بيفيم_كوماندس_كوماندس_ضبط_كوماند_يكسيكوت` | `pyvim.commands.commands.set_command_execute` | دالة |
| `بيفيم_كوماندس_كوماندس_فقط` | `pyvim.commands.commands.only` | دالة |
| `بيفيم_كوماندس_كوماندس_فيرتيكال_قسّم` | `pyvim.commands.commands.vertical_split` | دالة |
| `بيفيم_كوماندس_كوماندس_كمد` | `pyvim.commands.commands.cmd` | دالة |
| `بيفيم_كوماندس_كوماندس_كولور_ستشيم` | `pyvim.commands.commands.color_scheme` | دالة |
| `بيفيم_كوماندس_كوماندس_كويت` | `pyvim.commands.commands.quit` | دالة |
| `بيفيم_كوماندس_كوماندس_كويت_كل` | `pyvim.commands.commands.quit_all` | دالة |
| `بيفيم_كوماندس_كوماندس_كويت_نونزيرو` | `pyvim.commands.commands.quit_nonzero` | دالة |
| `بيفيم_كوماندس_كوماندس_لوكاتيون_كمد` | `pyvim.commands.commands.location_cmd` | دالة |
| `بيفيم_كوماندس_كوماندس_نو_ريلاتيف_رقم` | `pyvim.commands.commands.no_relative_number` | دالة |
| `بيفيم_كوماندس_كوماندس_هوريزونتال_قسّم` | `pyvim.commands.commands.horizontal_split` | دالة |
| `بيفيم_كوماندس_كوماندس_هيد` | `pyvim.commands.commands.hide` | دالة |
| `بيفيم_كوماندس_كوماندس_هيلب` | `pyvim.commands.commands.help` | دالة |
| `بيفيم_كوماندس_كوماندس_ونبرينتابل_شو` | `pyvim.commands.commands.unprintable_show` | دالة |
| `بيفيم_كوماندس_كوماندس_ونبرينتابل_هيد` | `pyvim.commands.commands.unprintable_hide` | دالة |
| `بيفيم_كوماندس_كوماندس_ويلد_مينو_شو` | `pyvim.commands.commands.wild_menu_show` | دالة |
| `بيفيم_كوماندس_كوماندس_ويلد_مينو_هيد` | `pyvim.commands.commands.wild_menu_hide` | دالة |
| `بيفيم_كوماندس_كوماندس_يملك_كوماند_هاندلير` | `pyvim.commands.commands.has_command_handler` | دالة |
| `بيفيم_كوماندس_كوماندس_ينابل_بريكيندينت` | `pyvim.commands.commands.enable_breakindent` | دالة |
| `بيفيم_كوماندس_كوماندس_ينابل_تيلديوب` | `pyvim.commands.commands.enable_tildeop` | دالة |
| `بيفيم_كوماندس_كوماندس_ينابل_كورسوركولومن` | `pyvim.commands.commands.enable_cursorcolumn` | دالة |
| `بيفيم_كوماندس_كوماندس_ينابل_كورسورلين` | `pyvim.commands.commands.enable_cursorline` | دالة |
| `بيفيم_كوماندس_كوماندس_ينابل_ماوس` | `pyvim.commands.commands.enable_mouse` | دالة |
| `بيفيم_كوماندس_كوماندس_ينابل_وراب` | `pyvim.commands.commands.enable_wrap` | دالة |
| `بيفيم_كوماندس_كوماندس_ينكسيرتش_ديسابل` | `pyvim.commands.commands.incsearch_disable` | دالة |
| `بيفيم_كوماندس_كوماندس_ينكسيرتش_ينابل` | `pyvim.commands.commands.incsearch_enable` | دالة |
| `بيفيم_كوماندس_كومبليتير_إنشاء_كوماند_كومبليتير` | `pyvim.commands.completer.create_command_completer` | دالة |
| `بيفيم_كوماندس_كومبليتير_بوفير_اسم_كومبليتير` | `pyvim.commands.completer.BufferNameCompleter` | دالة |
| `بيفيم_كوماندس_كومبليتير_بوفير_اسم_كومبليتير_جلب_كومبليتيونس` | `pyvim.commands.completer.BufferNameCompleter.get_completions` | دالة |
| `بيفيم_كوماندس_كومبليتير_كولور_ستشيم_كومبليتير` | `pyvim.commands.completer.ColorSchemeCompleter` | دالة |
| `بيفيم_كوماندس_كومبليتير_كولور_ستشيم_كومبليتير_جلب_كومبليتيونس` | `pyvim.commands.completer.ColorSchemeCompleter.get_completions` | دالة |
| `بيفيم_كوماندس_ليكسير_إنشاء_كوماند_ليكسير` | `pyvim.commands.lexer.create_command_lexer` | دالة |
| `بيفيم_كوماندس_هاندلير_هاندل_كوماند` | `pyvim.commands.handler.handle_command` | دالة |
| `بيفيم_كومبليتيون_دوكومينت_كلمات_كومبليتير` | `pyvim.completion.DocumentWordsCompleter` | دالة |
| `بيفيم_كومبليتيون_دوكومينت_كلمات_كومبليتير_جلب_كومبليتيونس` | `pyvim.completion.DocumentWordsCompleter.get_completions` | دالة |
| `بيفيم_كومبليتيون_دوكومينت_كومبليتير` | `pyvim.completion.DocumentCompleter` | دالة |
| `بيفيم_كومبليتيون_دوكومينت_كومبليتير_جلب_كومبليتيونس` | `pyvim.completion.DocumentCompleter.get_completions` | دالة |
| `بيفيم_لياوت_بوفير_قائمة_وفيرلي` | `pyvim.layout.BufferListOverlay` | دالة |
| `بيفيم_لياوت_بيفيم_سكرول_وفسيتس` | `pyvim.layout.PyvimScrollOffsets` | دالة |
| `بيفيم_لياوت_تابس_تولبار` | `pyvim.layout.TabsToolbar` | دالة |
| `بيفيم_لياوت_تابس_كونترول` | `pyvim.layout.TabsControl` | دالة |
| `بيفيم_لياوت_جلب_تيرمينال_تيتل` | `pyvim.layout.get_terminal_title` | دالة |
| `بيفيم_لياوت_ريبورت_ميساج_تولبار` | `pyvim.layout.ReportMessageToolbar` | دالة |
| `بيفيم_لياوت_ريبورتينج_بروسيسور` | `pyvim.layout.ReportingProcessor` | دالة |
| `بيفيم_لياوت_ريبورتينج_بروسيسور_ابلي_ترانسفورماتيون` | `pyvim.layout.ReportingProcessor.apply_transformation` | دالة |
| `بيفيم_لياوت_سيمبل_ارج_تولبار` | `pyvim.layout.SimpleArgToolbar` | دالة |
| `بيفيم_لياوت_كوماند_سطر` | `pyvim.layout.CommandLine` | دالة |
| `بيفيم_لياوت_ميساج_تولبار_بار` | `pyvim.layout.MessageToolbarBar` | دالة |
| `بيفيم_لياوت_نافذة_ستاتوس_بار` | `pyvim.layout.WindowStatusBar` | دالة |
| `بيفيم_لياوت_نافذة_ستاتوس_بار_رولير` | `pyvim.layout.WindowStatusBarRuler` | دالة |
| `بيفيم_لياوت_ويلكوم_ميساج_نافذة` | `pyvim.layout.WelcomeMessageWindow` | دالة |
| `بيفيم_لياوت_يديتور_لياوت` | `pyvim.layout.EditorLayout` | دالة |
| `بيفيم_لياوت_يديتور_لياوت_جلب_فيرتيكال_بوردير_حرف` | `pyvim.layout.EditorLayout.get_vertical_border_char` | دالة |
| `بيفيم_لياوت_يديتور_لياوت_حدّث` | `pyvim.layout.EditorLayout.update` | دالة |
| `بيفيم_ليكسير_دوكومينت_ليكسير` | `pyvim.lexer.DocumentLexer` | دالة |
| `بيفيم_ليكسير_دوكومينت_ليكسير_ليكس_دوكومينت` | `pyvim.lexer.DocumentLexer.lex_document` | دالة |
| `بيفيم_ليكسير_ديريكتوري_ليستينج_ليكسير` | `pyvim.lexer.DirectoryListingLexer` | دالة |
| `بيفيم_مفتاح_بيندينجس_إنشاء_مفتاح_بيندينجس` | `pyvim.key_bindings.create_key_bindings` | دالة |
| `بيفيم_نافذة_ارانجيمينت_H_قسّم` | `pyvim.window_arrangement.HSplit` | دالة |
| `بيفيم_نافذة_ارانجيمينت_V_قسّم` | `pyvim.window_arrangement.VSplit` | دالة |
| `بيفيم_نافذة_ارانجيمينت_افتح_بوفير_معلومات` | `pyvim.window_arrangement.OpenBufferInfo` | دالة |
| `بيفيم_نافذة_ارانجيمينت_تاب_باج` | `pyvim.window_arrangement.TabPage` | دالة |
| `بيفيم_نافذة_ارانجيمينت_تاب_باج_أغلق_اكتيف_نافذة` | `pyvim.window_arrangement.TabPage.close_active_window` | دالة |
| `بيفيم_نافذة_ارانجيمينت_تاب_باج_أغلق_يديتور_بوفير` | `pyvim.window_arrangement.TabPage.close_editor_buffer` | دالة |
| `بيفيم_نافذة_ارانجيمينت_تاب_باج_دورة_فوكوس` | `pyvim.window_arrangement.TabPage.cycle_focus` | دالة |
| `بيفيم_نافذة_ارانجيمينت_تاب_باج_شو_يديتور_بوفير` | `pyvim.window_arrangement.TabPage.show_editor_buffer` | دالة |
| `بيفيم_نافذة_ارانجيمينت_تاب_باج_فسبليت` | `pyvim.window_arrangement.TabPage.vsplit` | دالة |
| `بيفيم_نافذة_ارانجيمينت_تاب_باج_فيسيبل_يديتور_بوفيرس` | `pyvim.window_arrangement.TabPage.visible_editor_buffers` | دالة |
| `بيفيم_نافذة_ارانجيمينت_تاب_باج_نافذة_عدد` | `pyvim.window_arrangement.TabPage.window_count` | دالة |
| `بيفيم_نافذة_ارانجيمينت_تاب_باج_نوافذ` | `pyvim.window_arrangement.TabPage.windows` | دالة |
| `بيفيم_نافذة_ارانجيمينت_تاب_باج_هسبليت` | `pyvim.window_arrangement.TabPage.hsplit` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة` | `pyvim.window_arrangement.Window` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت` | `pyvim.window_arrangement.WindowArrangement` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_أغلق_بوفير` | `pyvim.window_arrangement.WindowArrangement.close_buffer` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_أغلق_تاب` | `pyvim.window_arrangement.WindowArrangement.close_tab` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_أغلق_نافذة` | `pyvim.window_arrangement.WindowArrangement.close_window` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_إنشاء_تاب` | `pyvim.window_arrangement.WindowArrangement.create_tab` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_افتح_بوفير` | `pyvim.window_arrangement.WindowArrangement.open_buffer` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_جلب_يديتور_بوفير_فور_بوفير_اسم` | `pyvim.window_arrangement.WindowArrangement.get_editor_buffer_for_buffer_name` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_جلب_يديتور_بوفير_فور_لوكاتيون` | `pyvim.window_arrangement.WindowArrangement.get_editor_buffer_for_location` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_جو_إلى_التالي_بوفير` | `pyvim.window_arrangement.WindowArrangement.go_to_next_buffer` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_جو_إلى_التالي_تاب` | `pyvim.window_arrangement.WindowArrangement.go_to_next_tab` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_جو_إلى_بريفياوس_بوفير` | `pyvim.window_arrangement.WindowArrangement.go_to_previous_buffer` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_جو_إلى_بريفياوس_تاب` | `pyvim.window_arrangement.WindowArrangement.go_to_previous_tab` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_جو_إلى_بوفير` | `pyvim.window_arrangement.WindowArrangement.go_to_buffer` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_دورة_فوكوس` | `pyvim.window_arrangement.WindowArrangement.cycle_focus` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_شو_يديتور_بوفير` | `pyvim.window_arrangement.WindowArrangement.show_editor_buffer` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_فسبليت` | `pyvim.window_arrangement.WindowArrangement.vsplit` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_قائمة_افتح_بوفيرس` | `pyvim.window_arrangement.WindowArrangement.list_open_buffers` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_كيب_فقط_كورينت_نافذة` | `pyvim.window_arrangement.WindowArrangement.keep_only_current_window` | دالة |
| `بيفيم_نافذة_ارانجيمينت_نافذة_ارانجيمينت_هسبليت` | `pyvim.window_arrangement.WindowArrangement.hsplit` | دالة |
| `بيفيم_يديتور_بوفير_يديتور_بوفير` | `pyvim.editor_buffer.EditorBuffer` | دالة |
| `بيفيم_يديتور_بوفير_يديتور_بوفير_اكتب` | `pyvim.editor_buffer.EditorBuffer.write` | دالة |
| `بيفيم_يديتور_بوفير_يديتور_بوفير_جلب_ديسبلي_اسم` | `pyvim.editor_buffer.EditorBuffer.get_display_name` | دالة |
| `بيفيم_يديتور_بوفير_يديتور_بوفير_ريلود` | `pyvim.editor_buffer.EditorBuffer.reload` | دالة |
| `بيفيم_يديتور_بوفير_يديتور_بوفير_شغّل_ريبورتير` | `pyvim.editor_buffer.EditorBuffer.run_reporter` | دالة |
| `بيفيم_يديتور_يديتور` | `pyvim.editor.Editor` | دالة |
| `بيفيم_يديتور_يديتور_تزامن_ويث_برومبت_تولكيت` | `pyvim.editor.Editor.sync_with_prompt_toolkit` | دالة |
| `بيفيم_يديتور_يديتور_حمّل_ينيتيال_فيليس` | `pyvim.editor.Editor.load_initial_files` | دالة |
| `بيفيم_يديتور_يديتور_شغّل` | `pyvim.editor.Editor.run` | دالة |
| `بيفيم_يديتور_يديتور_شو_ميساج` | `pyvim.editor.Editor.show_message` | دالة |
| `بيفيم_يديتور_يديتور_شو_هيلب` | `pyvim.editor.Editor.show_help` | دالة |
| `بيفيم_يديتور_يديتور_ليف_كوماند_نمط` | `pyvim.editor.Editor.leave_command_mode` | دالة |
| `بيفيم_يديتور_يديتور_وس_كولورستشيم` | `pyvim.editor.Editor.use_colorscheme` | دالة |
| `بيفيم_يديتور_يديتور_ينتير_كوماند_نمط` | `pyvim.editor.Editor.enter_command_mode` | دالة |
| `بيفيم_ينتري_بوينتس_شغّل_بيفيم_شغّل` | `pyvim.entry_points.run_pyvim.run` | دالة |
| `بيفيم_يو_أساس_يديتور_IO` | `pyvim.io.base.EditorIO` | دالة |
| `بيفيم_يو_أساس_يديتور_IO_اقرأ` | `pyvim.io.base.EditorIO.read` | دالة |
| `بيفيم_يو_أساس_يديتور_IO_اكتب` | `pyvim.io.base.EditorIO.write` | دالة |
| `بيفيم_يو_أساس_يديتور_IO_كان_افتح_لوكاتيون` | `pyvim.io.base.EditorIO.can_open_location` | دالة |
| `بيفيم_يو_أساس_يديتور_IO_يسدير` | `pyvim.io.base.EditorIO.isdir` | دالة |
| `بيفيم_يو_أساس_يديتور_IO_يكسيستس` | `pyvim.io.base.EditorIO.exists` | دالة |
| `بيفيم_يو_باكيندس_G_اضمم_ملف_IO` | `pyvim.io.backends.GZipFileIO` | دالة |
| `بيفيم_يو_باكيندس_G_اضمم_ملف_IO_اقرأ` | `pyvim.io.backends.GZipFileIO.read` | دالة |
| `بيفيم_يو_باكيندس_G_اضمم_ملف_IO_اكتب` | `pyvim.io.backends.GZipFileIO.write` | دالة |
| `بيفيم_يو_باكيندس_G_اضمم_ملف_IO_كان_افتح_لوكاتيون` | `pyvim.io.backends.GZipFileIO.can_open_location` | دالة |
| `بيفيم_يو_باكيندس_G_اضمم_ملف_IO_يكسيستس` | `pyvim.io.backends.GZipFileIO.exists` | دالة |
| `بيفيم_يو_باكيندس_ديريكتوري_IO` | `pyvim.io.backends.DirectoryIO` | دالة |
| `بيفيم_يو_باكيندس_ديريكتوري_IO_اقرأ` | `pyvim.io.backends.DirectoryIO.read` | دالة |
| `بيفيم_يو_باكيندس_ديريكتوري_IO_اكتب` | `pyvim.io.backends.DirectoryIO.write` | دالة |
| `بيفيم_يو_باكيندس_ديريكتوري_IO_كان_افتح_لوكاتيون` | `pyvim.io.backends.DirectoryIO.can_open_location` | دالة |
| `بيفيم_يو_باكيندس_ديريكتوري_IO_يسدير` | `pyvim.io.backends.DirectoryIO.isdir` | دالة |
| `بيفيم_يو_باكيندس_ديريكتوري_IO_يكسيستس` | `pyvim.io.backends.DirectoryIO.exists` | دالة |
| `بيفيم_يو_باكيندس_ملف_IO` | `pyvim.io.backends.FileIO` | دالة |
| `بيفيم_يو_باكيندس_ملف_IO_اقرأ` | `pyvim.io.backends.FileIO.read` | دالة |
| `بيفيم_يو_باكيندس_ملف_IO_اكتب` | `pyvim.io.backends.FileIO.write` | دالة |
| `بيفيم_يو_باكيندس_ملف_IO_كان_افتح_لوكاتيون` | `pyvim.io.backends.FileIO.can_open_location` | دالة |
| `بيفيم_يو_باكيندس_ملف_IO_يكسيستس` | `pyvim.io.backends.FileIO.exists` | دالة |
| `بيفيم_يو_باكيندس_هتب_IO` | `pyvim.io.backends.HttpIO` | دالة |
| `بيفيم_يو_باكيندس_هتب_IO_اقرأ` | `pyvim.io.backends.HttpIO.read` | دالة |
| `بيفيم_يو_باكيندس_هتب_IO_اكتب` | `pyvim.io.backends.HttpIO.write` | دالة |
| `بيفيم_يو_باكيندس_هتب_IO_كان_افتح_لوكاتيون` | `pyvim.io.backends.HttpIO.can_open_location` | دالة |
| `بيفيم_يو_باكيندس_هتب_IO_يكسيستس` | `pyvim.io.backends.HttpIO.exists` | دالة |
| `بيفيم_ريبورتينج_WORD_تشاراكتيرس` | `pyvim.reporting.WORD_CHARACTERS` | ثابت |
| `بيفيم_لياوت_تابستوب_DOT` | `pyvim.layout.TABSTOP_DOT` | ثابت |
| `بيفيم_لياوت_ويلكوم_ميساج_WIDTH` | `pyvim.layout.WELCOME_MESSAGE_WIDTH` | ثابت |
| `بيفيم_لياوت_ويلكوم_ميساج_هيغت` | `pyvim.layout.WELCOME_MESSAGE_HEIGHT` | ثابت |
| `بيفيم_هيلب_HELP_TEXT` | `pyvim.help.HELP_TEXT` | ثابت |
| `بيفيم_ويلكوم_ميساج_ويلكوم_ميساج_WIDTH` | `pyvim.welcome_message.WELCOME_MESSAGE_WIDTH` | ثابت |
| `بيفيم_ويلكوم_ميساج_ويلكوم_ميساج_هيغت` | `pyvim.welcome_message.WELCOME_MESSAGE_HEIGHT` | ثابت |
| `بيفيم_يديتور_HELP_TEXT` | `pyvim.editor.HELP_TEXT` | ثابت |
| `بيفيم_يديتور_بوفير_PTK3` | `pyvim.editor_buffer.PTK3` | ثابت |
