"""مولّد تلقائياً — مكتبة zhinst_utils لـ APL.

مكتبة zhinst للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zhinst، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZHINST_UTILS_FUNCS = {
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_HDAWG_تشانيل_موديل": "zhinst.timing_models.output_models.HDAWGChannelModel",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_HDAWG_تشانيل_موديل_جلب_سيجاوت_تأخير_حد": "zhinst.timing_models.output_models.HDAWGChannelModel.get_sigout_delay_limit",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_HDAWG_تشانيل_موديل_جلب_لاتينسي": "zhinst.timing_models.output_models.HDAWGChannelModel.get_latency",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_QA_تشانيل_اوت_موديل": "zhinst.timing_models.output_models.QAChannelOutModel",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_QA_تشانيل_اوت_موديل_جلب_سيجاوت_تأخير_حد": "zhinst.timing_models.output_models.QAChannelOutModel.get_sigout_delay_limit",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_QA_تشانيل_اوت_موديل_جلب_لاتينسي": "zhinst.timing_models.output_models.QAChannelOutModel.get_latency",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_SG_تشانيل_موديل": "zhinst.timing_models.output_models.SGChannelModel",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_SG_تشانيل_موديل_جلب_سيجاوت_تأخير_حد": "zhinst.timing_models.output_models.SGChannelModel.get_sigout_delay_limit",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_SG_تشانيل_موديل_جلب_لاتينسي": "zhinst.timing_models.output_models.SGChannelModel.get_latency",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_اليجنمينت_سيتينجس": "zhinst.timing_models.output_models.AlignmentSettings",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_بريكومبينساتيون_كونف": "zhinst.timing_models.output_models.PrecompensationConf",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_يكواليز_بليزيرو_سامبليس": "zhinst.timing_models.output_models.equalize_playzero_samples",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_PQSC_نمط": "zhinst.timing_models.feedback_model.PQSCMode",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_QA_نوع": "zhinst.timing_models.feedback_model.QAType",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_QCCS_سيستيم_ديسكريبتيون": "zhinst.timing_models.feedback_model.QCCSSystemDescription",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_QCCS_فيدباك_موديل": "zhinst.timing_models.feedback_model.QCCSFeedbackModel",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_QCCS_فيدباك_موديل_جلب_لاتينسي": "zhinst.timing_models.feedback_model.QCCSFeedbackModel.get_latency",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع": "zhinst.timing_models.feedback_model.SGType",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_جلب_فيدباك_سيستيم_ديسكريبتيون": "zhinst.timing_models.feedback_model.get_feedback_system_description",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_فيدباك_مسار": "zhinst.timing_models.feedback_model.FeedbackPath",
    "زهينست_تيمينج_موديلس_كومون_تريجير_ساورك": "zhinst.timing_models.common.TriggerSource",
    "زهينست_وتيلس_ابي_كومباتيبيليتي_تشيك_داتاسيرفير_ديفيك_كومباتيبيليتي": "zhinst.utils.api_compatibility.check_dataserver_device_compatibility",
    "زهينست_وتيلس_اوتو_جينيرات_فونكتيونس_بويلد_دوكسترينج_كونفيجور": "zhinst.utils.auto_generate_functions.build_docstring_configure",
    "زهينست_وتيلس_اوتو_جينيرات_فونكتيونس_كونفيجور_ماكير": "zhinst.utils.auto_generate_functions.configure_maker",
    "زهينست_وتيلس_ديفيك_ستاتوس_جلب_ديفيك_ستاتوسيس": "zhinst.utils.device_status.get_device_statuses",
    "زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم": "zhinst.utils.device_status.DeviceStatusFlag",
    "زهينست_وتيلس_شف_سويبير_إعداد": "zhinst.utils.shf_sweeper.Config",
    "زهينست_وتيلس_شف_سويبير_افج_إعداد": "zhinst.utils.shf_sweeper.AvgConfig",
    "زهينست_وتيلس_شف_سويبير_تريجير_إعداد": "zhinst.utils.shf_sweeper.TriggerConfig",
    "زهينست_وتيلس_شف_سويبير_رف_إعداد": "zhinst.utils.shf_sweeper.RfConfig",
    "زهينست_وتيلس_شف_سويبير_سويب_إعداد": "zhinst.utils.shf_sweeper.SweepConfig",
    "زهينست_وتيلس_شف_سويبير_شف_سويبير": "zhinst.utils.shf_sweeper.ShfSweeper",
    "زهينست_وتيلس_شف_سويبير_شف_سويبير_بلوت": "zhinst.utils.shf_sweeper.ShfSweeper.plot",
    "زهينست_وتيلس_شف_سويبير_شف_سويبير_جلب_كونفيجوراتيون": "zhinst.utils.shf_sweeper.ShfSweeper.get_configuration",
    "زهينست_وتيلس_شف_سويبير_شف_سويبير_جلب_نتيجة": "zhinst.utils.shf_sweeper.ShfSweeper.get_result",
    "زهينست_وتيلس_شف_سويبير_شف_سويبير_جلب_وفسيت_فريق_فيكتور": "zhinst.utils.shf_sweeper.ShfSweeper.get_offset_freq_vector",
    "زهينست_وتيلس_شف_سويبير_شف_سويبير_شغّل": "zhinst.utils.shf_sweeper.ShfSweeper.run",
    "زهينست_وتيلس_شف_سويبير_شف_سويبير_ضبط_إلى_ديفيك": "zhinst.utils.shf_sweeper.ShfSweeper.set_to_device",
    "زهينست_وتيلس_شف_سويبير_شف_سويبير_كونفيجور": "zhinst.utils.shf_sweeper.ShfSweeper.configure",
    "زهينست_وتيلس_شف_سويبير_ينفيلوب_إعداد": "zhinst.utils.shf_sweeper.EnvelopeConfig",
    "زهينست_وتيلس_شفسج_اكتب_إلى_وافيفورم_ميموري": "zhinst.utils.shfsg.write_to_waveform_memory",
    "زهينست_وتيلس_شفسج_جلب_بولس_مودولاتيون_سيتينجس": "zhinst.utils.shfsg.get_pulse_modulation_settings",
    "زهينست_وتيلس_شفسج_جلب_سين_جينيراتيون_سيتينجس": "zhinst.utils.shfsg.get_sine_generation_settings",
    "زهينست_وتيلس_شفسج_جلب_ماركير_اند_تريجير_سيتينجس": "zhinst.utils.shfsg.get_marker_and_trigger_settings",
    "زهينست_وتيلس_شفسج_حمّل_سيكوينسير_بروجرام": "zhinst.utils.shfsg.load_sequencer_program",
    "زهينست_وتيلس_شفسج_كونفيجور_تشانيل": "zhinst.utils.shfsg.configure_channel",
    "زهينست_وتيلس_شفسج_وبلود_كوماندتابل": "zhinst.utils.shfsg.upload_commandtable",
    "زهينست_وتيلس_شفسج_ينابل_سيكوينسير": "zhinst.utils.shfsg.enable_sequencer",
    "زهينست_وتيلس_شفقا_شفقا_أقصى_كوبيتس_بير_تشانيل": "zhinst.utils.shfqa.shfqa.max_qubits_per_channel",
    "زهينست_وتيلس_شفقا_شفقا_اكتب_إلى_وافيفورم_ميموري": "zhinst.utils.shfqa.shfqa.write_to_waveform_memory",
    "زهينست_وتيلس_شفقا_شفقا_بدء_كونتينواوس_سو_تريجير": "zhinst.utils.shfqa.shfqa.start_continuous_sw_trigger",
    "زهينست_وتيلس_شفقا_شفقا_جلب_تشانيل_سيتينجس": "zhinst.utils.shfqa.shfqa.get_channel_settings",
    "زهينست_وتيلس_شفقا_شفقا_جلب_سكوب_بيانات": "zhinst.utils.shfqa.shfqa.get_scope_data",
    "زهينست_وتيلس_شفقا_شفقا_جلب_سكوب_سيتينجس": "zhinst.utils.shfqa.shfqa.get_scope_settings",
    "زهينست_وتيلس_شفقا_شفقا_جلب_سيكوينسير_تريجيرينج_سيتينجس": "zhinst.utils.shfqa.shfqa.get_sequencer_triggering_settings",
    "زهينست_وتيلس_شفقا_شفقا_جلب_كونفيجور_ويغتيد_ينتيجراتيون_سيتينجس": "zhinst.utils.shfqa.shfqa.get_configure_weighted_integration_settings",
    "زهينست_وتيلس_شفقا_شفقا_جلب_نتيجة_لوجير_بيانات": "zhinst.utils.shfqa.shfqa.get_result_logger_data",
    "زهينست_وتيلس_شفقا_شفقا_جلب_نتيجة_لوجير_فور_ريداوت_سيتينجس": "zhinst.utils.shfqa.shfqa.get_result_logger_for_readout_settings",
    "زهينست_وتيلس_شفقا_شفقا_جلب_نتيجة_لوجير_فور_سبيكتروسكوبي_سيتينجس": "zhinst.utils.shfqa.shfqa.get_result_logger_for_spectroscopy_settings",
    "زهينست_وتيلس_شفقا_شفقا_حمّل_سيكوينسير_بروجرام": "zhinst.utils.shfqa.shfqa.load_sequencer_program",
    "زهينست_وتيلس_شفقا_شفقا_ينابل_سكوب": "zhinst.utils.shfqa.shfqa.enable_scope",
    "زهينست_وتيلس_شفقا_شفقا_ينابل_سيكوينسير": "zhinst.utils.shfqa.shfqa.enable_sequencer",
    "زهينست_وتيلس_شفقا_شفقا_ينابل_نتيجة_لوجير": "zhinst.utils.shfqa.shfqa.enable_result_logger",
    "زهينست_وتيلس_شفقا_مولتيستات_إعداد_إلى_ديفيك": "zhinst.utils.shfqa.multistate.config_to_device",
    "زهينست_وتيلس_شفقا_مولتيستات_جلب_سيتينجس_ترانساكتيون": "zhinst.utils.shfqa.multistate.get_settings_transaction",
    "زهينست_وتيلس_شفقا_مولتيستات_جلب_كوديتس_ريسولتس": "zhinst.utils.shfqa.multistate.get_qudits_results",
    "زهينست_وتيلس_شفقا_مولتيستات_كوديت_حالة": "zhinst.utils.shfqa.multistate.QuditState",
    "زهينست_وتيلس_شفقا_مولتيستات_كوديت_سيتينجس": "zhinst.utils.shfqa.multistate.QuditSettings",
    "زهينست_وتيلس_شفقا_مولتيستات_كوديت_سيتينجس_ريسيت_ثريشولدس_إلى_سينتير": "zhinst.utils.shfqa.multistate.QuditSettings.reset_thresholds_to_center",
    "زهينست_وتيلس_شفقا_مولتيستات_كوديت_سيتينجس_كالك_ثيوريتيكال_اسيجنمينت_فيك": "zhinst.utils.shfqa.multistate.QuditSettings.calc_theoretical_assignment_vec",
    "زهينست_وتيلس_شفقا_مولتيستات_كوديت_سيتينجس_نورماليز_ويغتس": "zhinst.utils.shfqa.multistate.QuditSettings.normalize_weights",
    "زهينست_وتيلس_شفقا_مولتيستات_كومبار_ثريشولد": "zhinst.utils.shfqa.multistate.compare_threshold",
    "زهينست_وتيلس_شفقا_مولتيستات_ويغتيد_ينتيجراتيون": "zhinst.utils.shfqa.multistate.weighted_integration",
    "زهينست_وتيلس_شفقا_مولتيستات_ينتيجراتيون_ويغت": "zhinst.utils.shfqa.multistate.IntegrationWeight",
    "زهينست_وتيلس_شفقا_مولتيستات_ينتيجراتيون_ويغت_سكال": "zhinst.utils.shfqa.multistate.IntegrationWeight.scale",
    "زهينست_وتيلس_شفقا_مولتيستات_ينتيجراتيون_ويغت_سينتير_ثريشولد": "zhinst.utils.shfqa.multistate.IntegrationWeight.center_threshold",
    "زهينست_وتيلس_شفقا_مولتيستات_ينتيجراتيون_ويغت_سينتير_ثريشولد_ريف": "zhinst.utils.shfqa.multistate.IntegrationWeight.center_threshold_ref",
    "زهينست_وتيلس_شفقك_شفقك_أقصى_كوبيتس_بير_قا_تشانيل": "zhinst.utils.shfqc.shfqc.max_qubits_per_qa_channel",
    "زهينست_وتيلس_شفقك_شفقك_اكتب_إلى_وافيفورم_ميموري": "zhinst.utils.shfqc.shfqc.write_to_waveform_memory",
    "زهينست_وتيلس_شفقك_شفقك_بدء_كونتينواوس_سو_تريجير": "zhinst.utils.shfqc.shfqc.start_continuous_sw_trigger",
    "زهينست_وتيلس_شفقك_شفقك_جلب_سكوب_بيانات": "zhinst.utils.shfqc.shfqc.get_scope_data",
    "زهينست_وتيلس_شفقك_شفقك_جلب_نتيجة_لوجير_بيانات": "zhinst.utils.shfqc.shfqc.get_result_logger_data",
    "زهينست_وتيلس_شفقك_شفقك_حمّل_سيكوينسير_بروجرام": "zhinst.utils.shfqc.shfqc.load_sequencer_program",
    "زهينست_وتيلس_شفقك_شفقك_كونفيجور_بولس_مودولاتيون": "zhinst.utils.shfqc.shfqc.configure_pulse_modulation",
    "زهينست_وتيلس_شفقك_شفقك_كونفيجور_سج_تشانيل": "zhinst.utils.shfqc.shfqc.configure_sg_channel",
    "زهينست_وتيلس_شفقك_شفقك_كونفيجور_سكوب": "zhinst.utils.shfqc.shfqc.configure_scope",
    "زهينست_وتيلس_شفقك_شفقك_كونفيجور_سين_جينيراتيون": "zhinst.utils.shfqc.shfqc.configure_sine_generation",
    "زهينست_وتيلس_شفقك_شفقك_كونفيجور_قا_تشانيل": "zhinst.utils.shfqc.shfqc.configure_qa_channel",
    "زهينست_وتيلس_شفقك_شفقك_كونفيجور_قا_سيكوينسير_تريجيرينج": "zhinst.utils.shfqc.shfqc.configure_qa_sequencer_triggering",
    "زهينست_وتيلس_شفقك_شفقك_كونفيجور_ماركير_اند_تريجير": "zhinst.utils.shfqc.shfqc.configure_marker_and_trigger",
    "زهينست_وتيلس_شفقك_شفقك_كونفيجور_نتيجة_لوجير_فور_ريداوت": "zhinst.utils.shfqc.shfqc.configure_result_logger_for_readout",
    "زهينست_وتيلس_شفقك_شفقك_كونفيجور_نتيجة_لوجير_فور_سبيكتروسكوبي": "zhinst.utils.shfqc.shfqc.configure_result_logger_for_spectroscopy",
    "زهينست_وتيلس_شفقك_شفقك_كونفيجور_ويغتيد_ينتيجراتيون": "zhinst.utils.shfqc.shfqc.configure_weighted_integration",
    "زهينست_وتيلس_شفقك_شفقك_وبلود_كوماندتابل": "zhinst.utils.shfqc.shfqc.upload_commandtable",
    "زهينست_وتيلس_شفقك_شفقك_ينابل_سكوب": "zhinst.utils.shfqc.shfqc.enable_scope",
    "زهينست_وتيلس_شفقك_شفقك_ينابل_سيكوينسير": "zhinst.utils.shfqc.shfqc.enable_sequencer",
    "زهينست_وتيلس_شفقك_شفقك_ينابل_نتيجة_لوجير": "zhinst.utils.shfqc.shfqc.enable_result_logger",
    "زهينست_وتيلس_وتيلس_إنشاء_ابي_سيسيون": "zhinst.utils.utils.create_api_session",
    "زهينست_وتيلس_وتيلس_ابي_سيرفير_فيرسيون_تشيك": "zhinst.utils.utils.api_server_version_check",
    "زهينست_وتيلس_وتيلس_اسيرت_نود_تشانجيس_إلى_يكسبيكتيد_قيمة": "zhinst.utils.utils.assert_node_changes_to_expected_value",
    "زهينست_وتيلس_وتيلس_افتراضي_اوتبوت_ميكسير_تشانيل": "zhinst.utils.utils.default_output_mixer_channel",
    "زهينست_وتيلس_وتيلس_انتظار_فور_حالة_تشانج": "zhinst.utils.utils.wait_for_state_change",
    "زهينست_وتيلس_وتيلس_اوتو_ديتيكت": "zhinst.utils.utils.autoDetect",
    "زهينست_وتيلس_وتيلس_اوتو_كونيكت": "zhinst.utils.utils.autoConnect",
    "زهينست_وتيلس_وتيلس_بارس_اوج_وافيفورم": "zhinst.utils.utils.parse_awg_waveform",
    "زهينست_وتيلس_وتيلس_بو_2_تك": "zhinst.utils.utils.bw2tc",
    "زهينست_وتيلس_وتيلس_بوتك_سكالينج_عامل": "zhinst.utils.utils.bwtc_scaling_factor",
    "زهينست_وتيلس_وتيلس_تشيك_فور_سامبليلوس": "zhinst.utils.utils.check_for_sampleloss",
    "زهينست_وتيلس_وتيلس_تك_2_بو": "zhinst.utils.utils.tc2bw",
    "زهينست_وتيلس_وتيلس_جلب_افتراضي_سيتينجس_مسار": "zhinst.utils.utils.get_default_settings_path",
    "زهينست_وتيلس_وتيلس_حمّل_زيكونترول_زيبين": "zhinst.utils.utils.load_zicontrol_zibin",
    "زهينست_وتيلس_وتيلس_حمّل_زيكونترول_كسف": "zhinst.utils.utils.load_zicontrol_csv",
    "زهينست_وتيلس_وتيلس_حمّل_سيتينجس": "zhinst.utils.utils.load_settings",
    "زهينست_وتيلس_وتيلس_حمّل_لابون_ديمود_كسف": "zhinst.utils.utils.load_labone_demod_csv",
    "زهينست_وتيلس_وتيلس_حمّل_لابون_كسف": "zhinst.utils.utils.load_labone_csv",
    "زهينست_وتيلس_وتيلس_حمّل_لابون_مات": "zhinst.utils.utils.load_labone_mat",
    "زهينست_وتيلس_وتيلس_ديسابل_يفيريثينج": "zhinst.utils.utils.disable_everything",
    "زهينست_وتيلس_وتيلس_ديفيسيس": "zhinst.utils.utils.devices",
    "زهينست_وتيلس_وتيلس_ساف_سيتينجس": "zhinst.utils.utils.save_settings",
    "زهينست_وتيلس_وتيلس_سيجين_اوتورانج": "zhinst.utils.utils.sigin_autorange",
    "زهينست_وتيلس_وتيلس_سيستيمتيم_إلى_تاريخ_ووقت": "zhinst.utils.utils.systemtime_to_datetime",
    "زهينست_وتيلس_وتيلس_فولت_رمس_إلى_دبم": "zhinst.utils.utils.volt_rms_to_dbm",
    "زهينست_وتيلس_وتيلس_كونفيرت_اوج_وافيفورم": "zhinst.utils.utils.convert_awg_waveform",
    "زهينست_وتيلس_يكسيبتيونس_كومباتيبيليتي_خطأ": "zhinst.utils.exceptions.CompatibilityError",
}

ZHINST_UTILS_CONSTS = {
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_MIN_بليزيرو_سامبليس": "zhinst.timing_models.output_models.MIN_PLAYZERO_SAMPLES",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_بليزيرو_جرانولاريتي": "zhinst.timing_models.output_models.PLAYZERO_GRANULARITY",
    "زهينست_تيمينج_موديلس_اوتبوت_موديلس_عينة_فريكوينسي": "zhinst.timing_models.output_models.SAMPLE_FREQUENCY",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_PQSC_نمط_ديكودير": "zhinst.timing_models.feedback_model.PQSCMode.DECODER",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_PQSC_نمط_ريجيستير_فوروارد": "zhinst.timing_models.feedback_model.PQSCMode.REGISTER_FORWARD",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_QA_نوع_SHFQA": "zhinst.timing_models.feedback_model.QAType.SHFQA",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_QA_نوع_SHFQC": "zhinst.timing_models.feedback_model.QAType.SHFQC",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع_HDAWG": "zhinst.timing_models.feedback_model.SGType.HDAWG",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع_SHFQC": "zhinst.timing_models.feedback_model.SGType.SHFQC",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_SG_نوع_SHFSG": "zhinst.timing_models.feedback_model.SGType.SHFSG",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_فيدباك_مسار_ZSYNC": "zhinst.timing_models.feedback_model.FeedbackPath.ZSYNC",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_فيدباك_مسار_ينتيرنال": "zhinst.timing_models.feedback_model.FeedbackPath.INTERNAL",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_مينيموم_سامبليس_UNTIL_ريداوت_كومبليت": "zhinst.timing_models.feedback_model.MINIMUM_SAMPLES_UNTIL_READOUT_COMPLETE",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_مينيموم_سامبليس_ينتيجراتيون_DELAY": "zhinst.timing_models.feedback_model.MINIMUM_SAMPLES_INTEGRATION_DELAY",
    "زهينست_تيمينج_موديلس_فيدباك_موديل_مينيموم_سامبليس_ينتيجراتيون_طول": "zhinst.timing_models.feedback_model.MINIMUM_SAMPLES_INTEGRATION_LENGTH",
    "زهينست_تيمينج_موديلس_كومون_MIN_بليزيرو_سامبليس": "zhinst.timing_models.common.MIN_PLAYZERO_SAMPLES",
    "زهينست_تيمينج_موديلس_كومون_بليزيرو_جرانولاريتي": "zhinst.timing_models.common.PLAYZERO_GRANULARITY",
    "زهينست_تيمينج_موديلس_كومون_تريجير_ساورك_ZSYNC": "zhinst.timing_models.common.TriggerSource.ZSYNC",
    "زهينست_تيمينج_موديلس_كومون_تريجير_ساورك_ينتيرنال": "zhinst.timing_models.common.TriggerSource.INTERNAL",
    "زهينست_تيمينج_موديلس_كومون_عينة_فريكوينسي": "zhinst.timing_models.common.SAMPLE_FREQUENCY",
    "زهينست_ديفيسيوتيلس_شفسج_SHFSG_MAX_سيجنال_جينيراتور_وافيفورم_طول": "zhinst.deviceutils.shfsg.SHFSG_MAX_SIGNAL_GENERATOR_WAVEFORM_LENGTH",
    "زهينست_ديفيسيوتيلس_شفسج_SHFSG_سامبلينج_فريكوينسي": "zhinst.deviceutils.shfsg.SHFSG_SAMPLING_FREQUENCY",
    "زهينست_ديفيسيوتيلس_شفقا_SHFQA_MAX_سيجنال_جينيراتور_كارير_COUNT": "zhinst.deviceutils.shfqa.SHFQA_MAX_SIGNAL_GENERATOR_CARRIER_COUNT",
    "زهينست_ديفيسيوتيلس_شفقا_SHFQA_MAX_سيجنال_جينيراتور_وافيفورم_طول": "zhinst.deviceutils.shfqa.SHFQA_MAX_SIGNAL_GENERATOR_WAVEFORM_LENGTH",
    "زهينست_ديفيسيوتيلس_شفقا_SHFQA_سامبلينج_فريكوينسي": "zhinst.deviceutils.shfqa.SHFQA_SAMPLING_FREQUENCY",
    "زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_CLEAR": "zhinst.utils.device_status.DeviceStatusFlag.CLEAR",
    "زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_FREE": "zhinst.utils.device_status.DeviceStatusFlag.FREE",
    "زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_FW_حدّث_IN_بروجريس": "zhinst.utils.device_status.DeviceStatusFlag.FW_UPDATE_IN_PROGRESS",
    "زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_FW_دونجراد_افيلابل": "zhinst.utils.device_status.DeviceStatusFlag.FW_DOWNGRADE_AVAILABLE",
    "زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_FW_دونجراد_ريكويريد": "zhinst.utils.device_status.DeviceStatusFlag.FW_DOWNGRADE_REQUIRED",
    "زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_FW_وبجراد_USB": "zhinst.utils.device_status.DeviceStatusFlag.FW_UPGRADE_USB",
    "زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_FW_وبجراد_افيلابل": "zhinst.utils.device_status.DeviceStatusFlag.FW_UPGRADE_AVAILABLE",
    "زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_FW_وبجراد_ريكويريد": "zhinst.utils.device_status.DeviceStatusFlag.FW_UPGRADE_REQUIRED",
    "زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_IN_USE": "zhinst.utils.device_status.DeviceStatusFlag.IN_USE",
    "زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_NOT_YET_READY": "zhinst.utils.device_status.DeviceStatusFlag.NOT_YET_READY",
    "زهينست_وتيلس_ديفيك_ستاتوس_ديفيك_ستاتوس_علم_ونكنون": "zhinst.utils.device_status.DeviceStatusFlag.UNKNOWN",
    "زهينست_وتيلس_شفسج_SHFSG_MAX_سيجنال_جينيراتور_وافيفورم_طول": "zhinst.utils.shfsg.SHFSG_MAX_SIGNAL_GENERATOR_WAVEFORM_LENGTH",
    "زهينست_وتيلس_شفسج_SHFSG_سامبلينج_فريكوينسي": "zhinst.utils.shfsg.SHFSG_SAMPLING_FREQUENCY",
    "زهينست_وتيلس_شفقا_SHFQA_MAX_سيجنال_جينيراتور_كارير_COUNT": "zhinst.utils.shfqa.SHFQA_MAX_SIGNAL_GENERATOR_CARRIER_COUNT",
    "زهينست_وتيلس_شفقا_SHFQA_MAX_سيجنال_جينيراتور_وافيفورم_طول": "zhinst.utils.shfqa.SHFQA_MAX_SIGNAL_GENERATOR_WAVEFORM_LENGTH",
    "زهينست_وتيلس_شفقا_SHFQA_سامبلينج_فريكوينسي": "zhinst.utils.shfqa.SHFQA_SAMPLING_FREQUENCY",
    "زهينست_وتيلس_شفقا_شفقا_SHFQA_MAX_سيجنال_جينيراتور_كارير_COUNT": "zhinst.utils.shfqa.shfqa.SHFQA_MAX_SIGNAL_GENERATOR_CARRIER_COUNT",
    "زهينست_وتيلس_شفقا_شفقا_SHFQA_MAX_سيجنال_جينيراتور_وافيفورم_طول": "zhinst.utils.shfqa.shfqa.SHFQA_MAX_SIGNAL_GENERATOR_WAVEFORM_LENGTH",
    "زهينست_وتيلس_شفقا_شفقا_SHFQA_سامبلينج_فريكوينسي": "zhinst.utils.shfqa.shfqa.SHFQA_SAMPLING_FREQUENCY",
    "زهينست_وتيلس_شفقا_مولتيستات_ديفيك_MAX_ستاتيس": "zhinst.utils.shfqa.multistate.DEVICE_MAX_STATES",
    "زهينست_وتيلس_شفقا_مولتيستات_ديفيك_MAX_ينتيجراتيون_LEN": "zhinst.utils.shfqa.multistate.DEVICE_MAX_INTEGRATION_LEN",
    "زهينست_وتيلس_شفقا_مولتيستات_ديفيك_MIN_ستاتيس": "zhinst.utils.shfqa.multistate.DEVICE_MIN_STATES",
}

IMPORT_MODULES = ['zhinst', 'zhinst.deviceutils.shfqa', 'zhinst.deviceutils.shfsg', 'zhinst.timing_models.common', 'zhinst.timing_models.feedback_model', 'zhinst.timing_models.output_models', 'zhinst.utils.api_compatibility', 'zhinst.utils.auto_generate_functions', 'zhinst.utils.device_status', 'zhinst.utils.exceptions', 'zhinst.utils.shf_sweeper', 'zhinst.utils.shfqa', 'zhinst.utils.shfqa.multistate', 'zhinst.utils.shfqa.shfqa', 'zhinst.utils.shfqc.shfqc', 'zhinst.utils.shfsg', 'zhinst.utils.utils']
IMPORT_CHECK = r"(?<![\w.])(?:zhinst)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZHINST_UTILS_HELP = [
    "# zhinst_utils - مكتبة zhinst للغة APL",
]

_ZHINST_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zhinst_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZHINST_UTILS_CONSTS:
        return ZHINST_UTILS_CONSTS[word]
    if word in ZHINST_UTILS_FUNCS:
        return ZHINST_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZHINST_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZHINST_UTILS_TOKEN.sub(_zhinst_utils_replace, text)
