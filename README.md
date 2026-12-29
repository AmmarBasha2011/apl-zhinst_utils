Last updated: 2026-12-05

# مكتبة zhinst_utils للغة APL

مكتبة zhinst للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `zhinst`.

## التثبيت

```
عمار مكتبة تحميل zhinst_utils
```

أو من داخل مشروعك:

```apl
استورد zhinst
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `zhinst`، فلازم تكون متسطبة:

```
pip install zhinst-utils
```

## الكلمات اللي بتضيفها

**171 عنصراً عربياً** (الدوال: 124، الثوابت: 47).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_HDAWG_تشانيل_موديل` | `zhinst.timing_models.output_models.HDAWGChannelModel` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_HDAWG_تشانيل_موديل_جلب_سيجاوت_تأخير_حد` | `zhinst.timing_models.output_models.HDAWGChannelModel.get_sigout_delay_limit` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_HDAWG_تشانيل_موديل_جلب_لاتينسي` | `zhinst.timing_models.output_models.HDAWGChannelModel.get_latency` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_QA_تشانيل_اوت_موديل` | `zhinst.timing_models.output_models.QAChannelOutModel` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_QA_تشانيل_اوت_موديل_جلب_سيجاوت_تأخير_حد` | `zhinst.timing_models.output_models.QAChannelOutModel.get_sigout_delay_limit` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_QA_تشانيل_اوت_موديل_جلب_لاتينسي` | `zhinst.timing_models.output_models.QAChannelOutModel.get_latency` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_SG_تشانيل_موديل` | `zhinst.timing_models.output_models.SGChannelModel` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_SG_تشانيل_موديل_جلب_سيجاوت_تأخير_حد` | `zhinst.timing_models.output_models.SGChannelModel.get_sigout_delay_limit` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_SG_تشانيل_موديل_جلب_لاتينسي` | `zhinst.timing_models.output_models.SGChannelModel.get_latency` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_اليجنمينت_سيتينجس` | `zhinst.timing_models.output_models.AlignmentSettings` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_بريكومبينساتيون_كونف` | `zhinst.timing_models.output_models.PrecompensationConf` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_يكواليز_بليزيرو_سامبليس` | `zhinst.timing_models.output_models.equalize_playzero_samples` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_PQSC_نمط` | `zhinst.timing_models.feedback_model.PQSCMode` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_QA_نوع` | `zhinst.timing_models.feedback_model.QAType` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_QCCS_سيستيم_ديسكريبتيون` | `zhinst.timing_models.feedback_model.QCCSSystemDescription` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_QCCS_فيدباك_موديل` | `zhinst.timing_models.feedback_model.QCCSFeedbackModel` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_QCCS_فيدباك_موديل_جلب_لاتينسي` | `zhinst.timing_models.feedback_model.QCCSFeedbackModel.get_latency` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع` | `zhinst.timing_models.feedback_model.SGType` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_جلب_فيدباك_سيستيم_ديسكريبتيون` | `zhinst.timing_models.feedback_model.get_feedback_system_description` | دالة |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_فيدباك_مسار` | `zhinst.timing_models.feedback_model.FeedbackPath` | دالة |
| `زهينست_تيمينج_موديلس_كومون_تريجير_ساورك` | `zhinst.timing_models.common.TriggerSource` | دالة |
| `زهينست_وتيلس_ابي_كومباتيبيليتي_تشيك_داتاسيرفير_ديفيك_كومباتيبيليتي` | `zhinst.utils.api_compatibility.check_dataserver_device_compatibility` | دالة |
| `زهينست_وتيلس_اوتو_جينيرات_فونكتيونس_بويلد_دوكسترينج_كونفيجور` | `zhinst.utils.auto_generate_functions.build_docstring_configure` | دالة |
| `زهينست_وتيلس_اوتو_جينيرات_فونكتيونس_كونفيجور_ماكير` | `zhinst.utils.auto_generate_functions.configure_maker` | دالة |
| `زهينست_وتيلس_ديفيك_ستاتوس_جلب_ديفيك_ستاتوسيس` | `zhinst.utils.device_status.get_device_statuses` | دالة |
| `زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم` | `zhinst.utils.device_status.DeviceStatusFlag` | دالة |
| `زهينست_وتيلس_شف_سويبير_إعداد` | `zhinst.utils.shf_sweeper.Config` | دالة |
| `زهينست_وتيلس_شف_سويبير_افج_إعداد` | `zhinst.utils.shf_sweeper.AvgConfig` | دالة |
| `زهينست_وتيلس_شف_سويبير_تريجير_إعداد` | `zhinst.utils.shf_sweeper.TriggerConfig` | دالة |
| `زهينست_وتيلس_شف_سويبير_رف_إعداد` | `zhinst.utils.shf_sweeper.RfConfig` | دالة |
| `زهينست_وتيلس_شف_سويبير_سويب_إعداد` | `zhinst.utils.shf_sweeper.SweepConfig` | دالة |
| `زهينست_وتيلس_شف_سويبير_شف_سويبير` | `zhinst.utils.shf_sweeper.ShfSweeper` | دالة |
| `زهينست_وتيلس_شف_سويبير_شف_سويبير_بلوت` | `zhinst.utils.shf_sweeper.ShfSweeper.plot` | دالة |
| `زهينست_وتيلس_شف_سويبير_شف_سويبير_جلب_كونفيجوراتيون` | `zhinst.utils.shf_sweeper.ShfSweeper.get_configuration` | دالة |
| `زهينست_وتيلس_شف_سويبير_شف_سويبير_جلب_نتيجة` | `zhinst.utils.shf_sweeper.ShfSweeper.get_result` | دالة |
| `زهينست_وتيلس_شف_سويبير_شف_سويبير_جلب_وفسيت_فريق_فيكتور` | `zhinst.utils.shf_sweeper.ShfSweeper.get_offset_freq_vector` | دالة |
| `زهينست_وتيلس_شف_سويبير_شف_سويبير_شغّل` | `zhinst.utils.shf_sweeper.ShfSweeper.run` | دالة |
| `زهينست_وتيلس_شف_سويبير_شف_سويبير_ضبط_إلى_ديفيك` | `zhinst.utils.shf_sweeper.ShfSweeper.set_to_device` | دالة |
| `زهينست_وتيلس_شف_سويبير_شف_سويبير_كونفيجور` | `zhinst.utils.shf_sweeper.ShfSweeper.configure` | دالة |
| `زهينست_وتيلس_شف_سويبير_ينفيلوب_إعداد` | `zhinst.utils.shf_sweeper.EnvelopeConfig` | دالة |
| `زهينست_وتيلس_شفسج_اكتب_إلى_وافيفورم_ميموري` | `zhinst.utils.shfsg.write_to_waveform_memory` | دالة |
| `زهينست_وتيلس_شفسج_جلب_بولس_مودولاتيون_سيتينجس` | `zhinst.utils.shfsg.get_pulse_modulation_settings` | دالة |
| `زهينست_وتيلس_شفسج_جلب_سين_جينيراتيون_سيتينجس` | `zhinst.utils.shfsg.get_sine_generation_settings` | دالة |
| `زهينست_وتيلس_شفسج_جلب_ماركير_اند_تريجير_سيتينجس` | `zhinst.utils.shfsg.get_marker_and_trigger_settings` | دالة |
| `زهينست_وتيلس_شفسج_حمّل_سيكوينسير_بروجرام` | `zhinst.utils.shfsg.load_sequencer_program` | دالة |
| `زهينست_وتيلس_شفسج_كونفيجور_تشانيل` | `zhinst.utils.shfsg.configure_channel` | دالة |
| `زهينست_وتيلس_شفسج_وبلود_كوماندتابل` | `zhinst.utils.shfsg.upload_commandtable` | دالة |
| `زهينست_وتيلس_شفسج_ينابل_سيكوينسير` | `zhinst.utils.shfsg.enable_sequencer` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_أقصى_كوبيتس_بير_تشانيل` | `zhinst.utils.shfqa.shfqa.max_qubits_per_channel` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_اكتب_إلى_وافيفورم_ميموري` | `zhinst.utils.shfqa.shfqa.write_to_waveform_memory` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_بدء_كونتينواوس_سو_تريجير` | `zhinst.utils.shfqa.shfqa.start_continuous_sw_trigger` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_جلب_تشانيل_سيتينجس` | `zhinst.utils.shfqa.shfqa.get_channel_settings` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_جلب_سكوب_بيانات` | `zhinst.utils.shfqa.shfqa.get_scope_data` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_جلب_سكوب_سيتينجس` | `zhinst.utils.shfqa.shfqa.get_scope_settings` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_جلب_سيكوينسير_تريجيرينج_سيتينجس` | `zhinst.utils.shfqa.shfqa.get_sequencer_triggering_settings` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_جلب_كونفيجور_ويغتيد_ينتيجراتيون_سيتينجس` | `zhinst.utils.shfqa.shfqa.get_configure_weighted_integration_settings` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_جلب_نتيجة_لوجير_بيانات` | `zhinst.utils.shfqa.shfqa.get_result_logger_data` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_جلب_نتيجة_لوجير_فور_ريداوت_سيتينجس` | `zhinst.utils.shfqa.shfqa.get_result_logger_for_readout_settings` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_جلب_نتيجة_لوجير_فور_سبيكتروسكوبي_سيتينجس` | `zhinst.utils.shfqa.shfqa.get_result_logger_for_spectroscopy_settings` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_حمّل_سيكوينسير_بروجرام` | `zhinst.utils.shfqa.shfqa.load_sequencer_program` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_ينابل_سكوب` | `zhinst.utils.shfqa.shfqa.enable_scope` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_ينابل_سيكوينسير` | `zhinst.utils.shfqa.shfqa.enable_sequencer` | دالة |
| `زهينست_وتيلس_شفقا_شفقا_ينابل_نتيجة_لوجير` | `zhinst.utils.shfqa.shfqa.enable_result_logger` | دالة |
| `زهينست_وتيلس_شفقا_مولتيستات_إعداد_إلى_ديفيك` | `zhinst.utils.shfqa.multistate.config_to_device` | دالة |
| `زهينست_وتيلس_شفقا_مولتيستات_جلب_سيتينجس_ترانساكتيون` | `zhinst.utils.shfqa.multistate.get_settings_transaction` | دالة |
| `زهينست_وتيلس_شفقا_مولتيستات_جلب_كوديتس_ريسولتس` | `zhinst.utils.shfqa.multistate.get_qudits_results` | دالة |
| `زهينست_وتيلس_شفقا_مولتيستات_كوديت_حالة` | `zhinst.utils.shfqa.multistate.QuditState` | دالة |
| `زهينست_وتيلس_شفقا_مولتيستات_كوديت_سيتينجس` | `zhinst.utils.shfqa.multistate.QuditSettings` | دالة |
| `زهينست_وتيلس_شفقا_مولتيستات_كوديت_سيتينجس_ريسيت_ثريشولدس_إلى_سينتير` | `zhinst.utils.shfqa.multistate.QuditSettings.reset_thresholds_to_center` | دالة |
| `زهينست_وتيلس_شفقا_مولتيستات_كوديت_سيتينجس_كالك_ثيوريتيكال_اسيجنمينت_فيك` | `zhinst.utils.shfqa.multistate.QuditSettings.calc_theoretical_assignment_vec` | دالة |
| `زهينست_وتيلس_شفقا_مولتيستات_كوديت_سيتينجس_نورماليز_ويغتس` | `zhinst.utils.shfqa.multistate.QuditSettings.normalize_weights` | دالة |
| `زهينست_وتيلس_شفقا_مولتيستات_كومبار_ثريشولد` | `zhinst.utils.shfqa.multistate.compare_threshold` | دالة |
| `زهينست_وتيلس_شفقا_مولتيستات_ويغتيد_ينتيجراتيون` | `zhinst.utils.shfqa.multistate.weighted_integration` | دالة |
| `زهينست_وتيلس_شفقا_مولتيستات_ينتيجراتيون_ويغت` | `zhinst.utils.shfqa.multistate.IntegrationWeight` | دالة |
| `زهينست_وتيلس_شفقا_مولتيستات_ينتيجراتيون_ويغت_سكال` | `zhinst.utils.shfqa.multistate.IntegrationWeight.scale` | دالة |
| `زهينست_وتيلس_شفقا_مولتيستات_ينتيجراتيون_ويغت_سينتير_ثريشولد` | `zhinst.utils.shfqa.multistate.IntegrationWeight.center_threshold` | دالة |
| `زهينست_وتيلس_شفقا_مولتيستات_ينتيجراتيون_ويغت_سينتير_ثريشولد_ريف` | `zhinst.utils.shfqa.multistate.IntegrationWeight.center_threshold_ref` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_أقصى_كوبيتس_بير_قا_تشانيل` | `zhinst.utils.shfqc.shfqc.max_qubits_per_qa_channel` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_اكتب_إلى_وافيفورم_ميموري` | `zhinst.utils.shfqc.shfqc.write_to_waveform_memory` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_بدء_كونتينواوس_سو_تريجير` | `zhinst.utils.shfqc.shfqc.start_continuous_sw_trigger` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_جلب_سكوب_بيانات` | `zhinst.utils.shfqc.shfqc.get_scope_data` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_جلب_نتيجة_لوجير_بيانات` | `zhinst.utils.shfqc.shfqc.get_result_logger_data` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_حمّل_سيكوينسير_بروجرام` | `zhinst.utils.shfqc.shfqc.load_sequencer_program` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_كونفيجور_بولس_مودولاتيون` | `zhinst.utils.shfqc.shfqc.configure_pulse_modulation` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_كونفيجور_سج_تشانيل` | `zhinst.utils.shfqc.shfqc.configure_sg_channel` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_كونفيجور_سكوب` | `zhinst.utils.shfqc.shfqc.configure_scope` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_كونفيجور_سين_جينيراتيون` | `zhinst.utils.shfqc.shfqc.configure_sine_generation` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_كونفيجور_قا_تشانيل` | `zhinst.utils.shfqc.shfqc.configure_qa_channel` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_كونفيجور_قا_سيكوينسير_تريجيرينج` | `zhinst.utils.shfqc.shfqc.configure_qa_sequencer_triggering` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_كونفيجور_ماركير_اند_تريجير` | `zhinst.utils.shfqc.shfqc.configure_marker_and_trigger` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_كونفيجور_نتيجة_لوجير_فور_ريداوت` | `zhinst.utils.shfqc.shfqc.configure_result_logger_for_readout` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_كونفيجور_نتيجة_لوجير_فور_سبيكتروسكوبي` | `zhinst.utils.shfqc.shfqc.configure_result_logger_for_spectroscopy` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_كونفيجور_ويغتيد_ينتيجراتيون` | `zhinst.utils.shfqc.shfqc.configure_weighted_integration` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_وبلود_كوماندتابل` | `zhinst.utils.shfqc.shfqc.upload_commandtable` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_ينابل_سكوب` | `zhinst.utils.shfqc.shfqc.enable_scope` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_ينابل_سيكوينسير` | `zhinst.utils.shfqc.shfqc.enable_sequencer` | دالة |
| `زهينست_وتيلس_شفقك_شفقك_ينابل_نتيجة_لوجير` | `zhinst.utils.shfqc.shfqc.enable_result_logger` | دالة |
| `زهينست_وتيلس_وتيلس_إنشاء_ابي_سيسيون` | `zhinst.utils.utils.create_api_session` | دالة |
| `زهينست_وتيلس_وتيلس_ابي_سيرفير_فيرسيون_تشيك` | `zhinst.utils.utils.api_server_version_check` | دالة |
| `زهينست_وتيلس_وتيلس_اسيرت_نود_تشانجيس_إلى_يكسبيكتيد_قيمة` | `zhinst.utils.utils.assert_node_changes_to_expected_value` | دالة |
| `زهينست_وتيلس_وتيلس_افتراضي_اوتبوت_ميكسير_تشانيل` | `zhinst.utils.utils.default_output_mixer_channel` | دالة |
| `زهينست_وتيلس_وتيلس_انتظار_فور_حالة_تشانج` | `zhinst.utils.utils.wait_for_state_change` | دالة |
| `زهينست_وتيلس_وتيلس_اوتو_ديتيكت` | `zhinst.utils.utils.autoDetect` | دالة |
| `زهينست_وتيلس_وتيلس_اوتو_كونيكت` | `zhinst.utils.utils.autoConnect` | دالة |
| `زهينست_وتيلس_وتيلس_بارس_اوج_وافيفورم` | `zhinst.utils.utils.parse_awg_waveform` | دالة |
| `زهينست_وتيلس_وتيلس_بو_2_تك` | `zhinst.utils.utils.bw2tc` | دالة |
| `زهينست_وتيلس_وتيلس_بوتك_سكالينج_عامل` | `zhinst.utils.utils.bwtc_scaling_factor` | دالة |
| `زهينست_وتيلس_وتيلس_تشيك_فور_سامبليلوس` | `zhinst.utils.utils.check_for_sampleloss` | دالة |
| `زهينست_وتيلس_وتيلس_تك_2_بو` | `zhinst.utils.utils.tc2bw` | دالة |
| `زهينست_وتيلس_وتيلس_جلب_افتراضي_سيتينجس_مسار` | `zhinst.utils.utils.get_default_settings_path` | دالة |
| `زهينست_وتيلس_وتيلس_حمّل_زيكونترول_زيبين` | `zhinst.utils.utils.load_zicontrol_zibin` | دالة |
| `زهينست_وتيلس_وتيلس_حمّل_زيكونترول_كسف` | `zhinst.utils.utils.load_zicontrol_csv` | دالة |
| `زهينست_وتيلس_وتيلس_حمّل_سيتينجس` | `zhinst.utils.utils.load_settings` | دالة |
| `زهينست_وتيلس_وتيلس_حمّل_لابون_ديمود_كسف` | `zhinst.utils.utils.load_labone_demod_csv` | دالة |
| `زهينست_وتيلس_وتيلس_حمّل_لابون_كسف` | `zhinst.utils.utils.load_labone_csv` | دالة |
| `زهينست_وتيلس_وتيلس_حمّل_لابون_مات` | `zhinst.utils.utils.load_labone_mat` | دالة |
| `زهينست_وتيلس_وتيلس_ديسابل_يفيريثينج` | `zhinst.utils.utils.disable_everything` | دالة |
| `زهينست_وتيلس_وتيلس_ديفيسيس` | `zhinst.utils.utils.devices` | دالة |
| `زهينست_وتيلس_وتيلس_ساف_سيتينجس` | `zhinst.utils.utils.save_settings` | دالة |
| `زهينست_وتيلس_وتيلس_سيجين_اوتورانج` | `zhinst.utils.utils.sigin_autorange` | دالة |
| `زهينست_وتيلس_وتيلس_سيستيمتيم_إلى_تاريخ_ووقت` | `zhinst.utils.utils.systemtime_to_datetime` | دالة |
| `زهينست_وتيلس_وتيلس_فولت_رمس_إلى_دبم` | `zhinst.utils.utils.volt_rms_to_dbm` | دالة |
| `زهينست_وتيلس_وتيلس_كونفيرت_اوج_وافيفورم` | `zhinst.utils.utils.convert_awg_waveform` | دالة |
| `زهينست_وتيلس_يكسيبتيونس_كومباتيبيليتي_خطأ` | `zhinst.utils.exceptions.CompatibilityError` | دالة |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_MIN_بليزيرو_سامبليس` | `zhinst.timing_models.output_models.MIN_PLAYZERO_SAMPLES` | ثابت |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_بليزيرو_جرانولاريتي` | `zhinst.timing_models.output_models.PLAYZERO_GRANULARITY` | ثابت |
| `زهينست_تيمينج_موديلس_اوتبوت_موديلس_عينة_فريكوينسي` | `zhinst.timing_models.output_models.SAMPLE_FREQUENCY` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_PQSC_نمط_ديكودير` | `zhinst.timing_models.feedback_model.PQSCMode.DECODER` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_PQSC_نمط_ريجيستير_فوروارد` | `zhinst.timing_models.feedback_model.PQSCMode.REGISTER_FORWARD` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_QA_نوع_SHFQA` | `zhinst.timing_models.feedback_model.QAType.SHFQA` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_QA_نوع_SHFQC` | `zhinst.timing_models.feedback_model.QAType.SHFQC` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع_HDAWG` | `zhinst.timing_models.feedback_model.SGType.HDAWG` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع_SHFQC` | `zhinst.timing_models.feedback_model.SGType.SHFQC` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع_SHFSG` | `zhinst.timing_models.feedback_model.SGType.SHFSG` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_فيدباك_مسار_ZSYNC` | `zhinst.timing_models.feedback_model.FeedbackPath.ZSYNC` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_فيدباك_مسار_ينتيرنال` | `zhinst.timing_models.feedback_model.FeedbackPath.INTERNAL` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_مينيموم_سامبليس_UNTIL_ريداوت_كومبليت` | `zhinst.timing_models.feedback_model.MINIMUM_SAMPLES_UNTIL_READOUT_COMPLETE` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_مينيموم_سامبليس_ينتيجراتيون_DELAY` | `zhinst.timing_models.feedback_model.MINIMUM_SAMPLES_INTEGRATION_DELAY` | ثابت |
| `زهينست_تيمينج_موديلس_فيدباك_موديل_مينيموم_سامبليس_ينتيجراتيون_طول` | `zhinst.timing_models.feedback_model.MINIMUM_SAMPLES_INTEGRATION_LENGTH` | ثابت |
| `زهينست_تيمينج_موديلس_كومون_MIN_بليزيرو_سامبليس` | `zhinst.timing_models.common.MIN_PLAYZERO_SAMPLES` | ثابت |
| `زهينست_تيمينج_موديلس_كومون_بليزيرو_جرانولاريتي` | `zhinst.timing_models.common.PLAYZERO_GRANULARITY` | ثابت |
| `زهينست_تيمينج_موديلس_كومون_تريجير_ساورك_ZSYNC` | `zhinst.timing_models.common.TriggerSource.ZSYNC` | ثابت |
| `زهينست_تيمينج_موديلس_كومون_تريجير_ساورك_ينتيرنال` | `zhinst.timing_models.common.TriggerSource.INTERNAL` | ثابت |
| `زهينست_تيمينج_موديلس_كومون_عينة_فريكوينسي` | `zhinst.timing_models.common.SAMPLE_FREQUENCY` | ثابت |
| `زهينست_ديفيسيوتيلس_شفسج_SHFSG_MAX_سيجنال_جينيراتور_وافيفورم_طول` | `zhinst.deviceutils.shfsg.SHFSG_MAX_SIGNAL_GENERATOR_WAVEFORM_LENGTH` | ثابت |
| `زهينست_ديفيسيوتيلس_شفسج_SHFSG_سامبلينج_فريكوينسي` | `zhinst.deviceutils.shfsg.SHFSG_SAMPLING_FREQUENCY` | ثابت |
| `زهينست_ديفيسيوتيلس_شفقا_SHFQA_MAX_سيجنال_جينيراتور_كارير_COUNT` | `zhinst.deviceutils.shfqa.SHFQA_MAX_SIGNAL_GENERATOR_CARRIER_COUNT` | ثابت |
| `زهينست_ديفيسيوتيلس_شفقا_SHFQA_MAX_سيجنال_جينيراتور_وافيفورم_طول` | `zhinst.deviceutils.shfqa.SHFQA_MAX_SIGNAL_GENERATOR_WAVEFORM_LENGTH` | ثابت |
| `زهينست_ديفيسيوتيلس_شفقا_SHFQA_سامبلينج_فريكوينسي` | `zhinst.deviceutils.shfqa.SHFQA_SAMPLING_FREQUENCY` | ثابت |
| `زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_CLEAR` | `zhinst.utils.device_status.DeviceStatusFlag.CLEAR` | ثابت |
| `زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_FREE` | `zhinst.utils.device_status.DeviceStatusFlag.FREE` | ثابت |
| `زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_FW_حدّث_IN_بروجريس` | `zhinst.utils.device_status.DeviceStatusFlag.FW_UPDATE_IN_PROGRESS` | ثابت |
| `زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_FW_دونجراد_افيلابل` | `zhinst.utils.device_status.DeviceStatusFlag.FW_DOWNGRADE_AVAILABLE` | ثابت |
| `زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_FW_دونجراد_ريكويريد` | `zhinst.utils.device_status.DeviceStatusFlag.FW_DOWNGRADE_REQUIRED` | ثابت |
| `زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_FW_وبجراد_USB` | `zhinst.utils.device_status.DeviceStatusFlag.FW_UPGRADE_USB` | ثابت |
| `زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_FW_وبجراد_افيلابل` | `zhinst.utils.device_status.DeviceStatusFlag.FW_UPGRADE_AVAILABLE` | ثابت |
| `زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_FW_وبجراد_ريكويريد` | `zhinst.utils.device_status.DeviceStatusFlag.FW_UPGRADE_REQUIRED` | ثابت |
| `زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_IN_USE` | `zhinst.utils.device_status.DeviceStatusFlag.IN_USE` | ثابت |
| `زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_NOT_YET_READY` | `zhinst.utils.device_status.DeviceStatusFlag.NOT_YET_READY` | ثابت |
| `زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_ونكنون` | `zhinst.utils.device_status.DeviceStatusFlag.UNKNOWN` | ثابت |
| `زهينست_وتيلس_شفسج_SHFSG_MAX_سيجنال_جينيراتور_وافيفورم_طول` | `zhinst.utils.shfsg.SHFSG_MAX_SIGNAL_GENERATOR_WAVEFORM_LENGTH` | ثابت |
| `زهينست_وتيلس_شفسج_SHFSG_سامبلينج_فريكوينسي` | `zhinst.utils.shfsg.SHFSG_SAMPLING_FREQUENCY` | ثابت |
| `زهينست_وتيلس_شفقا_SHFQA_MAX_سيجنال_جينيراتور_كارير_COUNT` | `zhinst.utils.shfqa.SHFQA_MAX_SIGNAL_GENERATOR_CARRIER_COUNT` | ثابت |
| `زهينست_وتيلس_شفقا_SHFQA_MAX_سيجنال_جينيراتور_وافيفورم_طول` | `zhinst.utils.shfqa.SHFQA_MAX_SIGNAL_GENERATOR_WAVEFORM_LENGTH` | ثابت |
| `زهينست_وتيلس_شفقا_SHFQA_سامبلينج_فريكوينسي` | `zhinst.utils.shfqa.SHFQA_SAMPLING_FREQUENCY` | ثابت |
| `زهينست_وتيلس_شفقا_شفقا_SHFQA_MAX_سيجنال_جينيراتور_كارير_COUNT` | `zhinst.utils.shfqa.shfqa.SHFQA_MAX_SIGNAL_GENERATOR_CARRIER_COUNT` | ثابت |
| `زهينست_وتيلس_شفقا_شفقا_SHFQA_MAX_سيجنال_جينيراتور_وافيفورم_طول` | `zhinst.utils.shfqa.shfqa.SHFQA_MAX_SIGNAL_GENERATOR_WAVEFORM_LENGTH` | ثابت |
| `زهينست_وتيلس_شفقا_شفقا_SHFQA_سامبلينج_فريكوينسي` | `zhinst.utils.shfqa.shfqa.SHFQA_SAMPLING_FREQUENCY` | ثابت |
| `زهينست_وتيلس_شفقا_مولتيستات_ديفيك_MAX_ستاتيس` | `zhinst.utils.shfqa.multistate.DEVICE_MAX_STATES` | ثابت |
| `زهينست_وتيلس_شفقا_مولتيستات_ديفيك_MAX_ينتيجراتيون_LEN` | `zhinst.utils.shfqa.multistate.DEVICE_MAX_INTEGRATION_LEN` | ثابت |
| `زهينست_وتيلس_شفقا_مولتيستات_ديفيك_MIN_ستاتيس` | `zhinst.utils.shfqa.multistate.DEVICE_MIN_STATES` | ثابت |
