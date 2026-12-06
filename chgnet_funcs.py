"""مولّد تلقائياً — مكتبة chgnet لـ APL.

مكتبة chgnet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chgnet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHGNET_FUNCS = {
    "تشجنيت_بيانات_داتاسيت_CIF_بيانات": "chgnet.data.dataset.CIFData",
    "تشجنيت_بيانات_داتاسيت_جراف_بيانات": "chgnet.data.dataset.GraphData",
    "تشجنيت_بيانات_داتاسيت_جراف_بيانات_جلب_ترين_فال_تيست_لودير": "chgnet.data.dataset.GraphData.get_train_val_test_loader",
    "تشجنيت_بيانات_داتاسيت_جلب_ترين_فال_تيست_لودير": "chgnet.data.dataset.get_train_val_test_loader",
    "تشجنيت_بيانات_داتاسيت_جلب_لودير": "chgnet.data.dataset.get_loader",
    "تشجنيت_بيانات_داتاسيت_ستروكتور_بيانات": "chgnet.data.dataset.StructureData",
    "تشجنيت_بيانات_داتاسيت_ستروكتور_بيانات_فروم_فاسب": "chgnet.data.dataset.StructureData.from_vasp",
    "تشجنيت_بيانات_داتاسيت_ستروكتور_جسون_بيانات": "chgnet.data.dataset.StructureJsonData",
    "تشجنيت_بيانات_داتاسيت_ستروكتور_جسون_بيانات_جلب_ترين_فال_تيست_لودير": "chgnet.data.dataset.StructureJsonData.get_train_val_test_loader",
    "تشجنيت_بيانات_داتاسيت_كولات_جرافس": "chgnet.data.dataset.collate_graphs",
    "تشجنيت_ترينير_ترينير_ترينير": "chgnet.trainer.trainer.Trainer",
    "تشجنيت_ترينير_ترينير_ترينير_ترين": "chgnet.trainer.trainer.Trainer.train",
    "تشجنيت_ترينير_ترينير_ترينير_جلب_بيست_موديل": "chgnet.trainer.trainer.Trainer.get_best_model",
    "تشجنيت_ترينير_ترينير_ترينير_حمّل": "chgnet.trainer.trainer.Trainer.load",
    "تشجنيت_ترينير_ترينير_ترينير_ساف": "chgnet.trainer.trainer.Trainer.save",
    "تشجنيت_ترينير_ترينير_ترينير_ساف_تشيكبوينت": "chgnet.trainer.trainer.Trainer.save_checkpoint",
    "تشجنيت_ترينير_ترينير_ترينير_موف_إلى": "chgnet.trainer.trainer.Trainer.move_to",
    "تشجنيت_ترينير_ترينير_كومبينيد_لوس": "chgnet.trainer.trainer.CombinedLoss",
    "تشجنيت_ترينير_ترينير_كومبينيد_لوس_فوروارد": "chgnet.trainer.trainer.CombinedLoss.forward",
    "تشجنيت_جراف_جراف_جراف": "chgnet.graph.graph.Graph",
    "تشجنيت_جراف_جراف_جراف_أضف_يدج": "chgnet.graph.graph.Graph.add_edge",
    "تشجنيت_جراف_جراف_جراف_إلى": "chgnet.graph.graph.Graph.to",
    "تشجنيت_جراف_جراف_جراف_ادجاسينسي_قائمة": "chgnet.graph.graph.Graph.adjacency_list",
    "تشجنيت_جراف_جراف_جراف_اس_قاموس": "chgnet.graph.graph.Graph.as_dict",
    "تشجنيت_جراف_جراف_جراف_سطر_جراف_ادجاسينسي_قائمة": "chgnet.graph.graph.Graph.line_graph_adjacency_list",
    "تشجنيت_جراف_جراف_جراف_ونديريكتيد_2_ديريكتيد": "chgnet.graph.graph.Graph.undirected2directed",
    "تشجنيت_جراف_جراف_ديريكتيد_يدج": "chgnet.graph.graph.DirectedEdge",
    "تشجنيت_جراف_جراف_ديريكتيد_يدج_ماك_ونديريكتيد": "chgnet.graph.graph.DirectedEdge.make_undirected",
    "تشجنيت_جراف_جراف_نود": "chgnet.graph.graph.Node",
    "تشجنيت_جراف_جراف_نود_أضف_نيغبور": "chgnet.graph.graph.Node.add_neighbor",
    "تشجنيت_جراف_جراف_ونديريكتيد_يدج": "chgnet.graph.graph.UndirectedEdge",
    "تشجنيت_جراف_جراف_يدج": "chgnet.graph.graph.Edge",
    "تشجنيت_جراف_كريستالجراف_كريستال_جراف": "chgnet.graph.crystalgraph.CrystalGraph",
    "تشجنيت_جراف_كريستالجراف_كريستال_جراف_إلى": "chgnet.graph.crystalgraph.CrystalGraph.to",
    "تشجنيت_جراف_كريستالجراف_كريستال_جراف_إلى_قاموس": "chgnet.graph.crystalgraph.CrystalGraph.to_dict",
    "تشجنيت_جراف_كريستالجراف_كريستال_جراف_ساف": "chgnet.graph.crystalgraph.CrystalGraph.save",
    "تشجنيت_جراف_كريستالجراف_كريستال_جراف_فروم_قاموس": "chgnet.graph.crystalgraph.CrystalGraph.from_dict",
    "تشجنيت_جراف_كريستالجراف_كريستال_جراف_فروم_ملف": "chgnet.graph.crystalgraph.CrystalGraph.from_file",
    "تشجنيت_جراف_كونفيرتير_كريستال_جراف_كونفيرتير": "chgnet.graph.converter.CrystalGraphConverter",
    "تشجنيت_جراف_كونفيرتير_كريستال_جراف_كونفيرتير_اس_قاموس": "chgnet.graph.converter.CrystalGraphConverter.as_dict",
    "تشجنيت_جراف_كونفيرتير_كريستال_جراف_كونفيرتير_ضبط_يسولاتيد_اتوم_ريسبونس": "chgnet.graph.converter.CrystalGraphConverter.set_isolated_atom_response",
    "تشجنيت_جراف_كونفيرتير_كريستال_جراف_كونفيرتير_فروم_قاموس": "chgnet.graph.converter.CrystalGraphConverter.from_dict",
    "تشجنيت_جراف_كونفيرتير_كريستال_جراف_كونفيرتير_فوروارد": "chgnet.graph.converter.CrystalGraphConverter.forward",
    "تشجنيت_موديل_باسيس_جاوسيان_يكسبانسيون": "chgnet.model.basis.GaussianExpansion",
    "تشجنيت_موديل_باسيس_جاوسيان_يكسبانسيون_يكسباند": "chgnet.model.basis.GaussianExpansion.expand",
    "تشجنيت_موديل_باسيس_راديال_بيسيل": "chgnet.model.basis.RadialBessel",
    "تشجنيت_موديل_باسيس_راديال_بيسيل_فوروارد": "chgnet.model.basis.RadialBessel.forward",
    "تشجنيت_موديل_باسيس_فاورير": "chgnet.model.basis.Fourier",
    "تشجنيت_موديل_باسيس_فاورير_فوروارد": "chgnet.model.basis.Fourier.forward",
    "تشجنيت_موديل_باسيس_كوتوف_كثير_حدود": "chgnet.model.basis.CutoffPolynomial",
    "تشجنيت_موديل_باسيس_كوتوف_كثير_حدود_فوروارد": "chgnet.model.basis.CutoffPolynomial.forward",
    "تشجنيت_موديل_ديناميكس_CHG_نيت_كالكولاتور": "chgnet.model.dynamics.CHGNetCalculator",
    "تشجنيت_موديل_ديناميكس_CHG_نيت_كالكولاتور_فروم_ملف": "chgnet.model.dynamics.CHGNetCalculator.from_file",
    "تشجنيت_موديل_ديناميكس_CHG_نيت_كالكولاتور_كالكولات": "chgnet.model.dynamics.CHGNetCalculator.calculate",
    "تشجنيت_موديل_ديناميكس_تراجيكتوري_وبسيرفير": "chgnet.model.dynamics.TrajectoryObserver",
    "تشجنيت_موديل_ديناميكس_تراجيكتوري_وبسيرفير_ساف": "chgnet.model.dynamics.TrajectoryObserver.save",
    "تشجنيت_موديل_ديناميكس_تراجيكتوري_وبسيرفير_كومبوت_ينيرجي": "chgnet.model.dynamics.TrajectoryObserver.compute_energy",
    "تشجنيت_موديل_ديناميكس_ستروكت_وبتيميزير": "chgnet.model.dynamics.StructOptimizer",
    "تشجنيت_موديل_ديناميكس_ستروكت_وبتيميزير_ريلاكس": "chgnet.model.dynamics.StructOptimizer.relax",
    "تشجنيت_موديل_ديناميكس_كريستال_فيس_وبسيرفير": "chgnet.model.dynamics.CrystalFeasObserver",
    "تشجنيت_موديل_ديناميكس_كريستال_فيس_وبسيرفير_ساف": "chgnet.model.dynamics.CrystalFeasObserver.save",
    "تشجنيت_موديل_ديناميكس_موليكولار_ديناميكس": "chgnet.model.dynamics.MolecularDynamics",
    "تشجنيت_موديل_ديناميكس_موليكولار_ديناميكس_شغّل": "chgnet.model.dynamics.MolecularDynamics.run",
    "تشجنيت_موديل_ديناميكس_موليكولار_ديناميكس_ضبط_اتومس": "chgnet.model.dynamics.MolecularDynamics.set_atoms",
    "تشجنيت_موديل_ديناميكس_موليكولار_ديناميكس_وبير_تريانجولار_سيل": "chgnet.model.dynamics.MolecularDynamics.upper_triangular_cell",
    "تشجنيت_موديل_ديناميكس_يكواتيون_من_حالة": "chgnet.model.dynamics.EquationOfState",
    "تشجنيت_موديل_ديناميكس_يكواتيون_من_حالة_جلب_بولك_مودولوس": "chgnet.model.dynamics.EquationOfState.get_bulk_modulus",
    "تشجنيت_موديل_ديناميكس_يكواتيون_من_حالة_جلب_كومبريسيبيليتي": "chgnet.model.dynamics.EquationOfState.get_compressibility",
    "تشجنيت_موديل_ديناميكس_يكواتيون_من_حالة_فيت": "chgnet.model.dynamics.EquationOfState.fit",
    "تشجنيت_موديل_فونكتيونس_MLP": "chgnet.model.functions.MLP",
    "تشجنيت_موديل_فونكتيونس_MLP_فوروارد": "chgnet.model.functions.MLP.forward",
    "تشجنيت_موديل_فونكتيونس_اجريجات": "chgnet.model.functions.aggregate",
    "تشجنيت_موديل_فونكتيونس_جاتيد_MLP": "chgnet.model.functions.GatedMLP",
    "تشجنيت_موديل_فونكتيونس_جاتيد_MLP_فوروارد": "chgnet.model.functions.GatedMLP.forward",
    "تشجنيت_موديل_فونكتيونس_جد_اكتيفاتيون": "chgnet.model.functions.find_activation",
    "تشجنيت_موديل_فونكتيونس_جد_نورماليزاتيون": "chgnet.model.functions.find_normalization",
    "تشجنيت_موديل_فونكتيونس_سكاليد_سي_LU": "chgnet.model.functions.ScaledSiLU",
    "تشجنيت_موديل_فونكتيونس_سكاليد_سي_LU_فوروارد": "chgnet.model.functions.ScaledSiLU.forward",
    "تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف": "chgnet.model.composition_model.AtomRef",
    "تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_جلب_سيت_ينيرجيس": "chgnet.model.composition_model.AtomRef.get_site_energies",
    "تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_فوروارد": "chgnet.model.composition_model.AtomRef.forward",
    "تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_فيت": "chgnet.model.composition_model.AtomRef.fit",
    "تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_ينيتياليز_فروم": "chgnet.model.composition_model.AtomRef.initialize_from",
    "تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_ينيتياليز_فروم_MPF": "chgnet.model.composition_model.AtomRef.initialize_from_MPF",
    "تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_ينيتياليز_فروم_M_بترج": "chgnet.model.composition_model.AtomRef.initialize_from_MPtrj",
    "تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_ينيتياليز_فروم_مب_ر_2_سكان": "chgnet.model.composition_model.AtomRef.initialize_from_mp_r2scan",
    "تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_ينيتياليز_فروم_نومبي": "chgnet.model.composition_model.AtomRef.initialize_from_numpy",
    "تشجنيت_موديل_كومبوسيتيون_موديل_كومبوسيتيون_موديل": "chgnet.model.composition_model.CompositionModel",
    "تشجنيت_موديل_كومبوسيتيون_موديل_كومبوسيتيون_موديل_فوروارد": "chgnet.model.composition_model.CompositionModel.forward",
    "تشجنيت_موديل_ليرس_اتوم_كونف": "chgnet.model.layers.AtomConv",
    "تشجنيت_موديل_ليرس_اتوم_كونف_فوروارد": "chgnet.model.layers.AtomConv.forward",
    "تشجنيت_موديل_ليرس_انجل_حدّث": "chgnet.model.layers.AngleUpdate",
    "تشجنيت_موديل_ليرس_انجل_حدّث_فوروارد": "chgnet.model.layers.AngleUpdate.forward",
    "تشجنيت_موديل_ليرس_بوند_كونف": "chgnet.model.layers.BondConv",
    "تشجنيت_موديل_ليرس_بوند_كونف_فوروارد": "chgnet.model.layers.BondConv.forward",
    "تشجنيت_موديل_ليرس_جراف_اتينتيون_اقرأ_اوت": "chgnet.model.layers.GraphAttentionReadOut",
    "تشجنيت_موديل_ليرس_جراف_اتينتيون_اقرأ_اوت_فوروارد": "chgnet.model.layers.GraphAttentionReadOut.forward",
    "تشجنيت_موديل_ليرس_جراف_بولينج": "chgnet.model.layers.GraphPooling",
    "تشجنيت_موديل_ليرس_جراف_بولينج_فوروارد": "chgnet.model.layers.GraphPooling.forward",
    "تشجنيت_موديل_موديل_CHG_نيت": "chgnet.model.model.CHGNet",
    "تشجنيت_موديل_موديل_CHG_نيت_اس_قاموس": "chgnet.model.model.CHGNet.as_dict",
    "تشجنيت_موديل_موديل_CHG_نيت_بريديكت_جراف": "chgnet.model.model.CHGNet.predict_graph",
    "تشجنيت_موديل_موديل_CHG_نيت_بريديكت_ستروكتور": "chgnet.model.model.CHGNet.predict_structure",
    "تشجنيت_موديل_موديل_CHG_نيت_توديكت": "chgnet.model.model.CHGNet.todict",
    "تشجنيت_موديل_موديل_CHG_نيت_حمّل": "chgnet.model.model.CHGNet.load",
    "تشجنيت_موديل_موديل_CHG_نيت_فروم_قاموس": "chgnet.model.model.CHGNet.from_dict",
    "تشجنيت_موديل_موديل_CHG_نيت_فروم_ملف": "chgnet.model.model.CHGNet.from_file",
    "تشجنيت_موديل_موديل_CHG_نيت_فوروارد": "chgnet.model.model.CHGNet.forward",
    "تشجنيت_موديل_موديل_باتشيد_جراف": "chgnet.model.model.BatchedGraph",
    "تشجنيت_موديل_موديل_باتشيد_جراف_فروم_جرافس": "chgnet.model.model.BatchedGraph.from_graphs",
    "تشجنيت_موديل_ينكوديرس_اتوم_يمبيدينج": "chgnet.model.encoders.AtomEmbedding",
    "تشجنيت_موديل_ينكوديرس_اتوم_يمبيدينج_فوروارد": "chgnet.model.encoders.AtomEmbedding.forward",
    "تشجنيت_موديل_ينكوديرس_انجل_ينكودير": "chgnet.model.encoders.AngleEncoder",
    "تشجنيت_موديل_ينكوديرس_انجل_ينكودير_فوروارد": "chgnet.model.encoders.AngleEncoder.forward",
    "تشجنيت_موديل_ينكوديرس_بوند_ينكودير": "chgnet.model.encoders.BondEncoder",
    "تشجنيت_موديل_ينكوديرس_بوند_ينكودير_فوروارد": "chgnet.model.encoders.BondEncoder.forward",
    "تشجنيت_وتيلس_فاسب_وتيلس_بارس_فاسب_دير": "chgnet.utils.vasp_utils.parse_vasp_dir",
    "تشجنيت_وتيلس_فاسب_وتيلس_سولف_تشارج_حسب_ماج": "chgnet.utils.vasp_utils.solve_charge_by_mag",
    "تشجنيت_وتيلس_كومون_وتيلس_اقرأ_جسون": "chgnet.utils.common_utils.read_json",
    "تشجنيت_وتيلس_كومون_وتيلس_اكتب_جسون": "chgnet.utils.common_utils.write_json",
    "تشجنيت_وتيلس_كومون_وتيلس_ديتيرمين_ديفيك": "chgnet.utils.common_utils.determine_device",
    "تشجنيت_وتيلس_كومون_وتيلس_كودا_ديفيسيس_مرتب_حسب_فري_ميم": "chgnet.utils.common_utils.cuda_devices_sorted_by_free_mem",
    "تشجنيت_وتيلس_كومون_وتيلس_ماي": "chgnet.utils.common_utils.mae",
    "تشجنيت_وتيلس_كومون_وتيلس_متوسط_ميتير": "chgnet.utils.common_utils.AverageMeter",
    "تشجنيت_وتيلس_كومون_وتيلس_متوسط_ميتير_حدّث": "chgnet.utils.common_utils.AverageMeter.update",
    "تشجنيت_وتيلس_كومون_وتيلس_متوسط_ميتير_ريسيت": "chgnet.utils.common_utils.AverageMeter.reset",
    "تشجنيت_وتيلس_كومون_وتيلس_مكدير": "chgnet.utils.common_utils.mkdir",
}

CHGNET_CONSTS = {
    "تشجنيت_ROOT": "chgnet.ROOT",
    "تشجنيت_بيانات_داتاسيت_TYPE_تشيكينج": "chgnet.data.dataset.TYPE_CHECKING",
    "تشجنيت_ترينير_ترينير_TYPE_تشيكينج": "chgnet.trainer.trainer.TYPE_CHECKING",
    "تشجنيت_جراف_كريستالجراف_TYPE_تشيكينج": "chgnet.graph.crystalgraph.TYPE_CHECKING",
    "تشجنيت_جراف_كونفيرتير_TYPE_تشيكينج": "chgnet.graph.converter.TYPE_CHECKING",
    "تشجنيت_موديل_ديناميكس_TYPE_تشيكينج": "chgnet.model.dynamics.TYPE_CHECKING",
    "تشجنيت_موديل_كومبوسيتيون_موديل_TYPE_تشيكينج": "chgnet.model.composition_model.TYPE_CHECKING",
    "تشجنيت_موديل_موديل_TYPE_تشيكينج": "chgnet.model.model.TYPE_CHECKING",
    "تشجنيت_وتيلس_فاسب_وتيلس_TYPE_تشيكينج": "chgnet.utils.vasp_utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['chgnet', 'chgnet.data.dataset', 'chgnet.graph.converter', 'chgnet.graph.crystalgraph', 'chgnet.graph.graph', 'chgnet.model.basis', 'chgnet.model.composition_model', 'chgnet.model.dynamics', 'chgnet.model.encoders', 'chgnet.model.functions', 'chgnet.model.layers', 'chgnet.model.model', 'chgnet.trainer.trainer', 'chgnet.utils.common_utils', 'chgnet.utils.vasp_utils']
IMPORT_CHECK = r"(?<![\w.])(?:chgnet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHGNET_HELP = [
    "# chgnet - مكتبة chgnet للغة APL",
]

_CHGNET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chgnet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHGNET_CONSTS:
        return CHGNET_CONSTS[word]
    if word in CHGNET_FUNCS:
        return CHGNET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHGNET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHGNET_TOKEN.sub(_chgnet_replace, text)
