"""مولّد تلقائياً — مكتبة melodie لـ APL.

مكتبة Melodie للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية Melodie، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MELODIE_FUNCS = {
    "ميلودي_الجوريثمس_الجوريثم_بارام_الجوريثم_باراميتيرس": "Melodie.algorithms.algorithm_param.AlgorithmParameters",
    "ميلودي_الجوريثمس_الجوريثم_بارام_الجوريثم_باراميتيرس_بارس_بارامس": "Melodie.algorithms.algorithm_param.AlgorithmParameters.parse_params",
    "ميلودي_الجوريثمس_الجوريثم_بارام_الجوريثم_باراميتيرس_باوندس": "Melodie.algorithms.algorithm_param.AlgorithmParameters.bounds",
    "ميلودي_الجوريثمس_الجوريثم_بارام_الجوريثم_باراميتيرس_جلب_اجينتس_باراميتيرس_مدى": "Melodie.algorithms.algorithm_param.AlgorithmParameters.get_agents_parameters_range",
    "ميلودي_الجوريثمس_جا_ميلودي_GA": "Melodie.algorithms.ga.MelodieGA",
    "ميلودي_الجوريثمس_جا_ميلودي_GA_شغّل": "Melodie.algorithms.ga.MelodieGA.run",
    "ميلودي_بيانات_كوليكتور_بروبيرتي_إلى_كوليكت": "Melodie.data_collector.PropertyToCollect",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور": "Melodie.data_collector.DataCollector",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_أضف_اجينت_بروبيرتي": "Melodie.data_collector.DataCollector.add_agent_property",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_أضف_كوستوم_كوليكتور": "Melodie.data_collector.DataCollector.add_custom_collector",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_أضف_ينفيرونمينت_بروبيرتي": "Melodie.data_collector.DataCollector.add_environment_property",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_ألحق_اجينت_بروبيرتيس_حسب_ريكوردس": "Melodie.data_collector.DataCollector.append_agent_properties_by_records",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_ألحق_ينفيرونمينت_بروبيرتيس": "Melodie.data_collector.DataCollector.append_environment_properties",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_اجينت_بروبيرتي_ناميس": "Melodie.data_collector.DataCollector.agent_property_names",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_اجينت_كونتينيرس": "Melodie.data_collector.DataCollector.agent_containers",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_جلب_سينجل_اجينت_بيانات": "Melodie.data_collector.DataCollector.get_single_agent_data",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_ساف": "Melodie.data_collector.DataCollector.save",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_ساف_داتافرام": "Melodie.data_collector.DataCollector.save_dataframe",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_سيتوب": "Melodie.data_collector.DataCollector.setup",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_كالك_وقت": "Melodie.data_collector.DataCollector.calc_time",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_كوليكت": "Melodie.data_collector.DataCollector.collect",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_كوليكت_اجينت_بروبيرتيس": "Melodie.data_collector.DataCollector.collect_agent_properties",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_كوليكت_سينجل_كوستوم_بروبيرتي": "Melodie.data_collector.DataCollector.collect_single_custom_property",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_كوليكت_كوستوم_بروبيرتيس": "Melodie.data_collector.DataCollector.collect_custom_properties",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_وقت_منقضي": "Melodie.data_collector.DataCollector.time_elapsed",
    "ميلودي_بيانات_كوليكتور_بيانات_كوليكتور_ينف_بروبيرتي_ناميس": "Melodie.data_collector.DataCollector.env_property_names",
    "ميلودي_بيانات_كوليكتور_فيكتوريزير": "Melodie.data_collector.vectorizer",
    "ميلودي_بيانات_لودير_بيانات_فرام_معلومات": "Melodie.data_loader.DataFrameInfo",
    "ميلودي_بيانات_لودير_بيانات_فرام_معلومات_تشيك_كولومن_ناميس": "Melodie.data_loader.DataFrameInfo.check_column_names",
    "ميلودي_بيانات_لودير_بيانات_لودير": "Melodie.data_loader.DataLoader",
    "ميلودي_بيانات_لودير_بيانات_لودير_امسح_ذاكرة_مؤقتة": "Melodie.data_loader.DataLoader.clear_cache",
    "ميلودي_بيانات_لودير_بيانات_لودير_جينيرات_سيناريوس": "Melodie.data_loader.DataLoader.generate_scenarios",
    "ميلودي_بيانات_لودير_بيانات_لودير_جينيرات_سيناريوس_فروم_داتافرام": "Melodie.data_loader.DataLoader.generate_scenarios_from_dataframe",
    "ميلودي_بيانات_لودير_بيانات_لودير_حمّل_داتافرام": "Melodie.data_loader.DataLoader.load_dataframe",
    "ميلودي_بيانات_لودير_بيانات_لودير_حمّل_سيناريوس": "Melodie.data_loader.DataLoader.load_scenarios",
    "ميلودي_بيانات_لودير_بيانات_لودير_حمّل_ماتريكس": "Melodie.data_loader.DataLoader.load_matrix",
    "ميلودي_بيانات_لودير_بيانات_لودير_داتافرام_جينيراتور": "Melodie.data_loader.DataLoader.dataframe_generator",
    "ميلودي_بيانات_لودير_بيانات_لودير_ريجيستير_داتافرام": "Melodie.data_loader.DataLoader.register_dataframe",
    "ميلودي_بيانات_لودير_بيانات_لودير_سيتوب": "Melodie.data_loader.DataLoader.setup",
    "ميلودي_بيانات_لودير_ماتريكس_معلومات": "Melodie.data_loader.MatrixInfo",
    "ميلودي_تابل_جينيراتور_بيانات_فرام_جينيراتور": "Melodie.table_generator.DataFrameGenerator",
    "ميلودي_تابل_جينيراتور_بيانات_فرام_جينيراتور_جين_اجينت_بارام_تابل_يتش_سيناريو": "Melodie.table_generator.DataFrameGenerator.gen_agent_param_table_each_scenario",
    "ميلودي_تابل_جينيراتور_بيانات_فرام_جينيراتور_جين_اجينت_بارامس": "Melodie.table_generator.DataFrameGenerator.gen_agent_params",
    "ميلودي_تابل_جينيراتور_بيانات_فرام_جينيراتور_ريسيت_ينكريمينت": "Melodie.table_generator.DataFrameGenerator.reset_increment",
    "ميلودي_تابل_جينيراتور_بيانات_فرام_جينيراتور_ضبط_رو_جينيراتور": "Melodie.table_generator.DataFrameGenerator.set_row_generator",
    "ميلودي_تابل_جينيراتور_بيانات_فرام_جينيراتور_كونفيرت_إلى_نوم_جينيراتور": "Melodie.table_generator.DataFrameGenerator.convert_to_num_generator",
    "ميلودي_تابل_جينيراتور_بيانات_فرام_جينيراتور_ينكريمينت": "Melodie.table_generator.DataFrameGenerator.increment",
    "ميلودي_ترينير_GA_ترينير_الجوريثم": "Melodie.trainer.GATrainerAlgorithm",
    "ميلودي_ترينير_GA_ترينير_الجوريثم_إيقاف": "Melodie.trainer.GATrainerAlgorithm.stop",
    "ميلودي_ترينير_GA_ترينير_الجوريثم_بر_تشيك": "Melodie.trainer.GATrainerAlgorithm.pre_check",
    "ميلودي_ترينير_GA_ترينير_الجوريثم_تارجيت_فونكتيون_إلى_ذاكرة_مؤقتة": "Melodie.trainer.GATrainerAlgorithm.target_function_to_cache",
    "ميلودي_ترينير_GA_ترينير_الجوريثم_جلب_اجينت_بارامس": "Melodie.trainer.GATrainerAlgorithm.get_agent_params",
    "ميلودي_ترينير_GA_ترينير_الجوريثم_جينيرات_تارجيت_فونكتيون": "Melodie.trainer.GATrainerAlgorithm.generate_target_function",
    "ميلودي_ترينير_GA_ترينير_الجوريثم_ريكورد_اجينت_بروبيرتيس": "Melodie.trainer.GATrainerAlgorithm.record_agent_properties",
    "ميلودي_ترينير_GA_ترينير_الجوريثم_سيتوب_اجينت_لوكاتيونس": "Melodie.trainer.GATrainerAlgorithm.setup_agent_locations",
    "ميلودي_ترينير_GA_ترينير_الجوريثم_شغّل": "Melodie.trainer.GATrainerAlgorithm.run",
    "ميلودي_ترينير_GA_ترينير_الجوريثم_كالك_كوف_دف": "Melodie.trainer.GATrainerAlgorithm.calc_cov_df",
    "ميلودي_ترينير_GA_ترينير_الجوريثم_ميتا": "Melodie.trainer.GATrainerAlgorithmMeta",
    "ميلودي_ترينير_GA_ترينير_بارامس": "Melodie.trainer.GATrainerParams",
    "ميلودي_ترينير_GA_ترينير_بارامس_فروم_داتافرام_ريكورد": "Melodie.trainer.GATrainerParams.from_dataframe_record",
    "ميلودي_ترينير_اجينت_كونتينير_ماناجير": "Melodie.trainer.AgentContainerManager",
    "ميلودي_ترينير_اجينت_كونتينير_ماناجير_أضف_كونتينير": "Melodie.trainer.AgentContainerManager.add_container",
    "ميلودي_ترينير_اجينت_كونتينير_ماناجير_جلب_اجينت_كونتينير": "Melodie.trainer.AgentContainerManager.get_agent_container",
    "ميلودي_ترينير_تارجيت_فكن_ذاكرة_مؤقتة": "Melodie.trainer.TargetFcnCache",
    "ميلودي_ترينير_تارجيت_فكن_ذاكرة_مؤقتة_بيست_قيمة": "Melodie.trainer.TargetFcnCache.best_value",
    "ميلودي_ترينير_تارجيت_فكن_ذاكرة_مؤقتة_ضبط_اجينت_تارجيت_قيمة": "Melodie.trainer.TargetFcnCache.set_agent_target_value",
    "ميلودي_ترينير_تارجيت_فكن_ذاكرة_مؤقتة_لوكوب_اجينت_تارجيت_قيمة": "Melodie.trainer.TargetFcnCache.lookup_agent_target_value",
    "ميلودي_ترينير_ترينير": "Melodie.trainer.Trainer",
    "ميلودي_ترينير_ترينير_أضف_اجينت_بروبيرتي": "Melodie.trainer.Trainer.add_agent_property",
    "ميلودي_ترينير_ترينير_أضف_اجينت_ترينينج_بروبيرتي": "Melodie.trainer.Trainer.add_agent_training_property",
    "ميلودي_ترينير_ترينير_أضف_ينفيرونمينت_بروبيرتي": "Melodie.trainer.Trainer.add_environment_property",
    "ميلودي_ترينير_ترينير_الجوريثم_ميتا": "Melodie.trainer.TrainerAlgorithmMeta",
    "ميلودي_ترينير_ترينير_الجوريثم_ميتا_إلى_قاموس": "Melodie.trainer.TrainerAlgorithmMeta.to_dict",
    "ميلودي_ترينير_ترينير_تارجيت_فونكتيون": "Melodie.trainer.Trainer.target_function",
    "ميلودي_ترينير_ترينير_جلب_ترينير_سيناريو_كلس": "Melodie.trainer.Trainer.get_trainer_scenario_cls",
    "ميلودي_ترينير_ترينير_جينيرات_ترينير_بارامس_قائمة": "Melodie.trainer.Trainer.generate_trainer_params_list",
    "ميلودي_ترينير_ترينير_جينيرات_سيناريوس": "Melodie.trainer.Trainer.generate_scenarios",
    "ميلودي_ترينير_ترينير_سيتوب": "Melodie.trainer.Trainer.setup",
    "ميلودي_ترينير_ترينير_شغّل": "Melodie.trainer.Trainer.run",
    "ميلودي_ترينير_ترينير_شغّل_ونك_جديد": "Melodie.trainer.Trainer.run_once_new",
    "ميلودي_ترينير_ترينير_كوليكت_بيانات": "Melodie.trainer.Trainer.collect_data",
    "ميلودي_ترينير_ترينير_وتيليتي": "Melodie.trainer.Trainer.utility",
    "ميلودي_ترينير_ريلاتيد_اجينت_كونتينير_موديل": "Melodie.trainer.RelatedAgentContainerModel",
    "ميلودي_سيمولاتور_أساس_موديلينج_ماناجير": "Melodie.simulator.BaseModellingManager",
    "ميلودي_سيمولاتور_أساس_موديلينج_ماناجير_امسح_اوتبوت_تابليس": "Melodie.simulator.BaseModellingManager.clear_output_tables",
    "ميلودي_سيمولاتور_أساس_موديلينج_ماناجير_بر_شغّل": "Melodie.simulator.BaseModellingManager.pre_run",
    "ميلودي_سيمولاتور_أساس_موديلينج_ماناجير_جلب_داتافرام": "Melodie.simulator.BaseModellingManager.get_dataframe",
    "ميلودي_سيمولاتور_أساس_موديلينج_ماناجير_جلب_ماتريكس": "Melodie.simulator.BaseModellingManager.get_matrix",
    "ميلودي_سيمولاتور_أساس_موديلينج_ماناجير_جينيرات_سيناريوس": "Melodie.simulator.BaseModellingManager.generate_scenarios",
    "ميلودي_سيمولاتور_أساس_موديلينج_ماناجير_سوبوركير_بريرون": "Melodie.simulator.BaseModellingManager.subworker_prerun",
    "ميلودي_سيمولاتور_سيمولاتور": "Melodie.simulator.Simulator",
    "ميلودي_سيمولاتور_سيمولاتور_جينيرات_سيناريوس": "Melodie.simulator.Simulator.generate_scenarios",
    "ميلودي_سيمولاتور_سيمولاتور_سيتوب": "Melodie.simulator.Simulator.setup",
    "ميلودي_سيمولاتور_سيمولاتور_شغّل": "Melodie.simulator.Simulator.run",
    "ميلودي_سيمولاتور_سيمولاتور_شغّل_باراليل": "Melodie.simulator.Simulator.run_parallel",
    "ميلودي_سيمولاتور_سيمولاتور_شغّل_فيسوال": "Melodie.simulator.Simulator.run_visual",
    "ميلودي_سيمولاتور_سيمولاتور_شغّل_موديل": "Melodie.simulator.Simulator.run_model",
    "ميلودي_سيمولاتور_سيمولاتور_ميتا": "Melodie.simulator.SimulatorMeta",
    "ميلودي_سيمولاتور_سيمولاتور_ميتا_إلى_قاموس": "Melodie.simulator.SimulatorMeta.to_dict",
    "ميلودي_سيناريو_ماناجير_سيناريو": "Melodie.scenario_manager.Scenario",
    "ميلودي_سيناريو_ماناجير_سيناريو_إلى_جسون": "Melodie.scenario_manager.Scenario.to_json",
    "ميلودي_سيناريو_ماناجير_سيناريو_إلى_قاموس": "Melodie.scenario_manager.Scenario.to_dict",
    "ميلودي_سيناريو_ماناجير_سيناريو_انسخ": "Melodie.scenario_manager.Scenario.copy",
    "ميلودي_سيناريو_ماناجير_سيناريو_جلب_داتافرام": "Melodie.scenario_manager.Scenario.get_dataframe",
    "ميلودي_سيناريو_ماناجير_سيناريو_جلب_ماتريكس": "Melodie.scenario_manager.Scenario.get_matrix",
    "ميلودي_سيناريو_ماناجير_سيناريو_حمّل_بيانات": "Melodie.scenario_manager.Scenario.load_data",
    "ميلودي_سيناريو_ماناجير_سيناريو_حمّل_داتافرام": "Melodie.scenario_manager.Scenario.load_dataframe",
    "ميلودي_سيناريو_ماناجير_سيناريو_حمّل_ماتريكس": "Melodie.scenario_manager.Scenario.load_matrix",
    "ميلودي_سيناريو_ماناجير_سيناريو_سيتوب": "Melodie.scenario_manager.Scenario.setup",
    "ميلودي_سيناريو_ماناجير_سيناريو_سيتوب_بيانات": "Melodie.scenario_manager.Scenario.setup_data",
    "ميلودي_سيناريو_ماناجير_سيناريو_ينيتياليز": "Melodie.scenario_manager.Scenario.initialize",
    "ميلودي_كاليبراتور_GA_كاليبراتور_الجوريثم": "Melodie.calibrator.GACalibratorAlgorithm",
    "ميلودي_كاليبراتور_GA_كاليبراتور_الجوريثم_إيقاف": "Melodie.calibrator.GACalibratorAlgorithm.stop",
    "ميلودي_كاليبراتور_GA_كاليبراتور_الجوريثم_بر_تشيك": "Melodie.calibrator.GACalibratorAlgorithm.pre_check",
    "ميلودي_كاليبراتور_GA_كاليبراتور_الجوريثم_تارجيت_فونكتيون_إلى_ذاكرة_مؤقتة": "Melodie.calibrator.GACalibratorAlgorithm.target_function_to_cache",
    "ميلودي_كاليبراتور_GA_كاليبراتور_الجوريثم_جلب_بارامس": "Melodie.calibrator.GACalibratorAlgorithm.get_params",
    "ميلودي_كاليبراتور_GA_كاليبراتور_الجوريثم_جينيرات_تارجيت_فونكتيون": "Melodie.calibrator.GACalibratorAlgorithm.generate_target_function",
    "ميلودي_كاليبراتور_GA_كاليبراتور_الجوريثم_ريكورد_اجينت_بروبيرتيس": "Melodie.calibrator.GACalibratorAlgorithm.record_agent_properties",
    "ميلودي_كاليبراتور_GA_كاليبراتور_الجوريثم_شغّل": "Melodie.calibrator.GACalibratorAlgorithm.run",
    "ميلودي_كاليبراتور_GA_كاليبراتور_الجوريثم_كالك_كوف_دف": "Melodie.calibrator.GACalibratorAlgorithm.calc_cov_df",
    "ميلودي_كاليبراتور_GA_كاليبراتور_الجوريثم_ميتا": "Melodie.calibrator.GACalibratorAlgorithmMeta",
    "ميلودي_كاليبراتور_GA_كاليبراتور_بارامس": "Melodie.calibrator.GACalibratorParams",
    "ميلودي_كاليبراتور_GA_كاليبراتور_بارامس_فروم_داتافرام_ريكورد": "Melodie.calibrator.GACalibratorParams.from_dataframe_record",
    "ميلودي_كاليبراتور_كاليبراتور": "Melodie.calibrator.Calibrator",
    "ميلودي_كاليبراتور_كاليبراتور_أضف_سيناريو_كاليبراتينج_بروبيرتي": "Melodie.calibrator.Calibrator.add_scenario_calibrating_property",
    "ميلودي_كاليبراتور_كاليبراتور_أضف_ينفيرونمينت_بروبيرتي": "Melodie.calibrator.Calibrator.add_environment_property",
    "ميلودي_كاليبراتور_كاليبراتور_الجوريثم_ميتا": "Melodie.calibrator.CalibratorAlgorithmMeta",
    "ميلودي_كاليبراتور_كاليبراتور_الجوريثم_ميتا_إلى_قاموس": "Melodie.calibrator.CalibratorAlgorithmMeta.to_dict",
    "ميلودي_كاليبراتور_كاليبراتور_تارجيت_فونكتيون": "Melodie.calibrator.Calibrator.target_function",
    "ميلودي_كاليبراتور_كاليبراتور_جلب_بارامس_سيناريوس": "Melodie.calibrator.Calibrator.get_params_scenarios",
    "ميلودي_كاليبراتور_كاليبراتور_جينيرات_سيناريوس": "Melodie.calibrator.Calibrator.generate_scenarios",
    "ميلودي_كاليبراتور_كاليبراتور_ديستانك": "Melodie.calibrator.Calibrator.distance",
    "ميلودي_كاليبراتور_كاليبراتور_سيتوب": "Melodie.calibrator.Calibrator.setup",
    "ميلودي_كاليبراتور_كاليبراتور_شغّل": "Melodie.calibrator.Calibrator.run",
    "ميلودي_كاليبراتور_كاليبراتور_شغّل_ونك_جديد": "Melodie.calibrator.Calibrator.run_once_new",
    "ميلودي_كاليبراتور_كاليبراتور_كوليكت_بيانات": "Melodie.calibrator.Calibrator.collect_data",
    "ميلودي_موديل_موديل": "Melodie.model.Model",
    "ميلودي_موديل_موديل_إنشاء": "Melodie.model.Model.create",
    "ميلودي_موديل_موديل_إنشاء_اجينت_قائمة": "Melodie.model.Model.create_agent_list",
    "ميلودي_موديل_موديل_إنشاء_اجينت_كونتينير": "Melodie.model.Model.create_agent_container",
    "ميلودي_موديل_موديل_إنشاء_بيانات_كوليكتور": "Melodie.model.Model.create_data_collector",
    "ميلودي_موديل_موديل_إنشاء_جريد": "Melodie.model.Model.create_grid",
    "ميلودي_موديل_موديل_إنشاء_دب_كون": "Melodie.model.Model.create_db_conn",
    "ميلودي_موديل_موديل_إنشاء_نيتورك": "Melodie.model.Model.create_network",
    "ميلودي_موديل_موديل_إنشاء_ينفيرونمينت": "Melodie.model.Model.create_environment",
    "ميلودي_موديل_موديل_سيتوب": "Melodie.model.Model.setup",
    "ميلودي_موديل_موديل_شغّل": "Melodie.model.Model.run",
    "ميلودي_موديل_موديل_شغّل_راوتين": "Melodie.model.ModelRunRoutine",
    "ميلودي_موديل_موديل_مكرر": "Melodie.model.Model.iterator",
    "ميلودي_موديل_موديل_ينيت_فيسواليز": "Melodie.model.Model.init_visualize",
    "ميلودي_نيتورك_نيتورك": "Melodie.network.Network",
    "ميلودي_نيتورك_نيتورك_أضف_اجينت": "Melodie.network.Network.add_agent",
    "ميلودي_نيتورك_نيتورك_أضف_يدج": "Melodie.network.Network.add_edge",
    "ميلودي_نيتورك_نيتورك_إنشاء_يدج": "Melodie.network.Network.create_edge",
    "ميلودي_نيتورك_نيتورك_اجينت": "Melodie.network.NetworkAgent",
    "ميلودي_نيتورك_نيتورك_اجينت_ضبط_كاتيجوري": "Melodie.network.NetworkAgent.set_category",
    "ميلودي_نيتورك_نيتورك_احذف_اجينت": "Melodie.network.Network.remove_agent",
    "ميلودي_نيتورك_نيتورك_احذف_يدج": "Melodie.network.Network.remove_edge",
    "ميلودي_نيتورك_نيتورك_جلب_بوسيتيون": "Melodie.network.Network.get_position",
    "ميلودي_نيتورك_نيتورك_جلب_نود_يدجيس": "Melodie.network.Network.get_node_edges",
    "ميلودي_نيتورك_نيتورك_جلب_نيغبورس": "Melodie.network.Network.get_neighbors",
    "ميلودي_نيتورك_نيتورك_جلب_يدج": "Melodie.network.Network.get_edge",
    "ميلودي_نيتورك_نيتورك_حدّث_لياوت": "Melodie.network.Network.update_layout",
    "ميلودي_نيتورك_نيتورك_سيتوب": "Melodie.network.Network.setup",
    "ميلودي_نيتورك_نيتورك_سيتوب_اجينت_كونيكتيونس": "Melodie.network.Network.setup_agent_connections",
    "ميلودي_نيتورك_نيتورك_سيتوب_لياوت_كريتور": "Melodie.network.Network.setup_layout_creator",
    "ميلودي_نيتورك_نيتورك_كل_اجينتس": "Melodie.network.Network.all_agents",
    "ميلودي_نيتورك_يدج": "Melodie.network.Edge",
    "ميلودي_نيتورك_يدج_بوست_سيتوب": "Melodie.network.Edge.post_setup",
    "ميلودي_نيتورك_يدج_سيتوب": "Melodie.network.Edge.setup",
    "ميلودي_وتيلس_بروفيلير_شغّل_بروفيل": "Melodie.utils.profiler.run_profile",
    "ميلودي_وتيلس_تشيكير_ارجس_تشيك": "Melodie.utils.checker.args_check",
    "ميلودي_وتيلس_سيستيم_معلومات_جلب_سيستيم_معلومات": "Melodie.utils.system_info.get_system_info",
    "ميلودي_وتيلس_سيستيم_معلومات_ميلودي_فيرسيون": "Melodie.utils.system_info.melodie_version",
    "ميلودي_وتيلس_سيستيم_معلومات_هل_نوافذ": "Melodie.utils.system_info.is_windows",
    "ميلودي_وتيلس_ونساف_ونساف": "Melodie.utils.unsafe.Unsafe",
    "ميلودي_وتيلس_ونساف_ونساف_إنشاء_جيتير_حسب_نص": "Melodie.utils.unsafe.Unsafe.create_getter_by_str",
    "ميلودي_وتيلس_ونساف_ونساف_إنشاء_سيتير_حسب_نص": "Melodie.utils.unsafe.Unsafe.create_setter_by_str",
    "ميلودي_يليمينت_يليمينت": "Melodie.element.Element",
    "ميلودي_يليمينت_يليمينت_ضبط_بارامس": "Melodie.element.Element.set_params",
}

MELODIE_CONSTS = {
    "ميلودي_TYPE_تشيكينج": "Melodie.TYPE_CHECKING",
    "ميلودي_VEC_تيمبلات": "Melodie.VEC_TEMPLATE",
    "ميلودي_بيانات_كوليكتور_TYPE_تشيكينج": "Melodie.data_collector.TYPE_CHECKING",
    "ميلودي_بيانات_كوليكتور_VEC_تيمبلات": "Melodie.data_collector.VEC_TEMPLATE",
    "ميلودي_بيانات_لودير_TYPE_تشيكينج": "Melodie.data_loader.TYPE_CHECKING",
    "ميلودي_بيانات_لودير_بيانات_فرام_معلومات_FORCE_بانداس": "Melodie.data_loader.DataFrameInfo.FORCE_PANDAS",
    "ميلودي_تابل_جينيراتور_TYPE_تشيكينج": "Melodie.table_generator.TYPE_CHECKING",
    "ميلودي_سقليت_FILE_سوفيكس": "Melodie.SQLITE_FILE_SUFFIX",
    "ميلودي_سيناريو_ماناجير_TYPE_تشيكينج": "Melodie.scenario_manager.TYPE_CHECKING",
    "ميلودي_كاليبراتور_TYPE_تشيكينج": "Melodie.calibrator.TYPE_CHECKING",
    "ميلودي_نيتورك_TYPE_تشيكينج": "Melodie.network.TYPE_CHECKING",
}

IMPORT_MODULES = ['Melodie', 'Melodie.algorithms.algorithm_param', 'Melodie.algorithms.ga', 'Melodie.calibrator', 'Melodie.data_collector', 'Melodie.data_loader', 'Melodie.element', 'Melodie.model', 'Melodie.network', 'Melodie.scenario_manager', 'Melodie.simulator', 'Melodie.table_generator', 'Melodie.trainer', 'Melodie.utils.checker', 'Melodie.utils.profiler', 'Melodie.utils.system_info', 'Melodie.utils.unsafe', 'Melodie.visualizer.actions', 'Melodie.visualizer.vis_agent_series', 'Melodie.visualizer.vis_charts', 'Melodie.visualizer.visualizer', 'Melodie.visualizer.visualizer_server']
IMPORT_CHECK = r"(?<![\w.])(?:Melodie)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MELODIE_HELP = [
    "# melodie - مكتبة Melodie للغة APL",
]

_MELODIE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _melodie_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MELODIE_CONSTS:
        return MELODIE_CONSTS[word]
    if word in MELODIE_FUNCS:
        return MELODIE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MELODIE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MELODIE_TOKEN.sub(_melodie_replace, text)
