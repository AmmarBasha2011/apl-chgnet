Last updated: 2026-12-06

# مكتبة chgnet للغة APL

مكتبة chgnet للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `chgnet`.

## التثبيت

```
عمار مكتبة تحميل chgnet
```

أو من داخل مشروعك:

```apl
استورد chgnet
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `chgnet`، فلازم تكون متسطبة:

```
pip install chgnet
```

## الكلمات اللي بتضيفها

**136 عنصراً عربياً** (الدوال: 127، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تشجنيت_بيانات_داتاسيت_CIF_بيانات` | `chgnet.data.dataset.CIFData` | دالة |
| `تشجنيت_بيانات_داتاسيت_جراف_بيانات` | `chgnet.data.dataset.GraphData` | دالة |
| `تشجنيت_بيانات_داتاسيت_جراف_بيانات_جلب_ترين_فال_تيست_لودير` | `chgnet.data.dataset.GraphData.get_train_val_test_loader` | دالة |
| `تشجنيت_بيانات_داتاسيت_جلب_ترين_فال_تيست_لودير` | `chgnet.data.dataset.get_train_val_test_loader` | دالة |
| `تشجنيت_بيانات_داتاسيت_جلب_لودير` | `chgnet.data.dataset.get_loader` | دالة |
| `تشجنيت_بيانات_داتاسيت_ستروكتور_بيانات` | `chgnet.data.dataset.StructureData` | دالة |
| `تشجنيت_بيانات_داتاسيت_ستروكتور_بيانات_فروم_فاسب` | `chgnet.data.dataset.StructureData.from_vasp` | دالة |
| `تشجنيت_بيانات_داتاسيت_ستروكتور_جسون_بيانات` | `chgnet.data.dataset.StructureJsonData` | دالة |
| `تشجنيت_بيانات_داتاسيت_ستروكتور_جسون_بيانات_جلب_ترين_فال_تيست_لودير` | `chgnet.data.dataset.StructureJsonData.get_train_val_test_loader` | دالة |
| `تشجنيت_بيانات_داتاسيت_كولات_جرافس` | `chgnet.data.dataset.collate_graphs` | دالة |
| `تشجنيت_ترينير_ترينير_ترينير` | `chgnet.trainer.trainer.Trainer` | دالة |
| `تشجنيت_ترينير_ترينير_ترينير_ترين` | `chgnet.trainer.trainer.Trainer.train` | دالة |
| `تشجنيت_ترينير_ترينير_ترينير_جلب_بيست_موديل` | `chgnet.trainer.trainer.Trainer.get_best_model` | دالة |
| `تشجنيت_ترينير_ترينير_ترينير_حمّل` | `chgnet.trainer.trainer.Trainer.load` | دالة |
| `تشجنيت_ترينير_ترينير_ترينير_ساف` | `chgnet.trainer.trainer.Trainer.save` | دالة |
| `تشجنيت_ترينير_ترينير_ترينير_ساف_تشيكبوينت` | `chgnet.trainer.trainer.Trainer.save_checkpoint` | دالة |
| `تشجنيت_ترينير_ترينير_ترينير_موف_إلى` | `chgnet.trainer.trainer.Trainer.move_to` | دالة |
| `تشجنيت_ترينير_ترينير_كومبينيد_لوس` | `chgnet.trainer.trainer.CombinedLoss` | دالة |
| `تشجنيت_ترينير_ترينير_كومبينيد_لوس_فوروارد` | `chgnet.trainer.trainer.CombinedLoss.forward` | دالة |
| `تشجنيت_جراف_جراف_جراف` | `chgnet.graph.graph.Graph` | دالة |
| `تشجنيت_جراف_جراف_جراف_أضف_يدج` | `chgnet.graph.graph.Graph.add_edge` | دالة |
| `تشجنيت_جراف_جراف_جراف_إلى` | `chgnet.graph.graph.Graph.to` | دالة |
| `تشجنيت_جراف_جراف_جراف_ادجاسينسي_قائمة` | `chgnet.graph.graph.Graph.adjacency_list` | دالة |
| `تشجنيت_جراف_جراف_جراف_اس_قاموس` | `chgnet.graph.graph.Graph.as_dict` | دالة |
| `تشجنيت_جراف_جراف_جراف_سطر_جراف_ادجاسينسي_قائمة` | `chgnet.graph.graph.Graph.line_graph_adjacency_list` | دالة |
| `تشجنيت_جراف_جراف_جراف_ونديريكتيد_2_ديريكتيد` | `chgnet.graph.graph.Graph.undirected2directed` | دالة |
| `تشجنيت_جراف_جراف_ديريكتيد_يدج` | `chgnet.graph.graph.DirectedEdge` | دالة |
| `تشجنيت_جراف_جراف_ديريكتيد_يدج_ماك_ونديريكتيد` | `chgnet.graph.graph.DirectedEdge.make_undirected` | دالة |
| `تشجنيت_جراف_جراف_نود` | `chgnet.graph.graph.Node` | دالة |
| `تشجنيت_جراف_جراف_نود_أضف_نيغبور` | `chgnet.graph.graph.Node.add_neighbor` | دالة |
| `تشجنيت_جراف_جراف_ونديريكتيد_يدج` | `chgnet.graph.graph.UndirectedEdge` | دالة |
| `تشجنيت_جراف_جراف_يدج` | `chgnet.graph.graph.Edge` | دالة |
| `تشجنيت_جراف_كريستالجراف_كريستال_جراف` | `chgnet.graph.crystalgraph.CrystalGraph` | دالة |
| `تشجنيت_جراف_كريستالجراف_كريستال_جراف_إلى` | `chgnet.graph.crystalgraph.CrystalGraph.to` | دالة |
| `تشجنيت_جراف_كريستالجراف_كريستال_جراف_إلى_قاموس` | `chgnet.graph.crystalgraph.CrystalGraph.to_dict` | دالة |
| `تشجنيت_جراف_كريستالجراف_كريستال_جراف_ساف` | `chgnet.graph.crystalgraph.CrystalGraph.save` | دالة |
| `تشجنيت_جراف_كريستالجراف_كريستال_جراف_فروم_قاموس` | `chgnet.graph.crystalgraph.CrystalGraph.from_dict` | دالة |
| `تشجنيت_جراف_كريستالجراف_كريستال_جراف_فروم_ملف` | `chgnet.graph.crystalgraph.CrystalGraph.from_file` | دالة |
| `تشجنيت_جراف_كونفيرتير_كريستال_جراف_كونفيرتير` | `chgnet.graph.converter.CrystalGraphConverter` | دالة |
| `تشجنيت_جراف_كونفيرتير_كريستال_جراف_كونفيرتير_اس_قاموس` | `chgnet.graph.converter.CrystalGraphConverter.as_dict` | دالة |
| `تشجنيت_جراف_كونفيرتير_كريستال_جراف_كونفيرتير_ضبط_يسولاتيد_اتوم_ريسبونس` | `chgnet.graph.converter.CrystalGraphConverter.set_isolated_atom_response` | دالة |
| `تشجنيت_جراف_كونفيرتير_كريستال_جراف_كونفيرتير_فروم_قاموس` | `chgnet.graph.converter.CrystalGraphConverter.from_dict` | دالة |
| `تشجنيت_جراف_كونفيرتير_كريستال_جراف_كونفيرتير_فوروارد` | `chgnet.graph.converter.CrystalGraphConverter.forward` | دالة |
| `تشجنيت_موديل_باسيس_جاوسيان_يكسبانسيون` | `chgnet.model.basis.GaussianExpansion` | دالة |
| `تشجنيت_موديل_باسيس_جاوسيان_يكسبانسيون_يكسباند` | `chgnet.model.basis.GaussianExpansion.expand` | دالة |
| `تشجنيت_موديل_باسيس_راديال_بيسيل` | `chgnet.model.basis.RadialBessel` | دالة |
| `تشجنيت_موديل_باسيس_راديال_بيسيل_فوروارد` | `chgnet.model.basis.RadialBessel.forward` | دالة |
| `تشجنيت_موديل_باسيس_فاورير` | `chgnet.model.basis.Fourier` | دالة |
| `تشجنيت_موديل_باسيس_فاورير_فوروارد` | `chgnet.model.basis.Fourier.forward` | دالة |
| `تشجنيت_موديل_باسيس_كوتوف_كثير_حدود` | `chgnet.model.basis.CutoffPolynomial` | دالة |
| `تشجنيت_موديل_باسيس_كوتوف_كثير_حدود_فوروارد` | `chgnet.model.basis.CutoffPolynomial.forward` | دالة |
| `تشجنيت_موديل_ديناميكس_CHG_نيت_كالكولاتور` | `chgnet.model.dynamics.CHGNetCalculator` | دالة |
| `تشجنيت_موديل_ديناميكس_CHG_نيت_كالكولاتور_فروم_ملف` | `chgnet.model.dynamics.CHGNetCalculator.from_file` | دالة |
| `تشجنيت_موديل_ديناميكس_CHG_نيت_كالكولاتور_كالكولات` | `chgnet.model.dynamics.CHGNetCalculator.calculate` | دالة |
| `تشجنيت_موديل_ديناميكس_تراجيكتوري_وبسيرفير` | `chgnet.model.dynamics.TrajectoryObserver` | دالة |
| `تشجنيت_موديل_ديناميكس_تراجيكتوري_وبسيرفير_ساف` | `chgnet.model.dynamics.TrajectoryObserver.save` | دالة |
| `تشجنيت_موديل_ديناميكس_تراجيكتوري_وبسيرفير_كومبوت_ينيرجي` | `chgnet.model.dynamics.TrajectoryObserver.compute_energy` | دالة |
| `تشجنيت_موديل_ديناميكس_ستروكت_وبتيميزير` | `chgnet.model.dynamics.StructOptimizer` | دالة |
| `تشجنيت_موديل_ديناميكس_ستروكت_وبتيميزير_ريلاكس` | `chgnet.model.dynamics.StructOptimizer.relax` | دالة |
| `تشجنيت_موديل_ديناميكس_كريستال_فيس_وبسيرفير` | `chgnet.model.dynamics.CrystalFeasObserver` | دالة |
| `تشجنيت_موديل_ديناميكس_كريستال_فيس_وبسيرفير_ساف` | `chgnet.model.dynamics.CrystalFeasObserver.save` | دالة |
| `تشجنيت_موديل_ديناميكس_موليكولار_ديناميكس` | `chgnet.model.dynamics.MolecularDynamics` | دالة |
| `تشجنيت_موديل_ديناميكس_موليكولار_ديناميكس_شغّل` | `chgnet.model.dynamics.MolecularDynamics.run` | دالة |
| `تشجنيت_موديل_ديناميكس_موليكولار_ديناميكس_ضبط_اتومس` | `chgnet.model.dynamics.MolecularDynamics.set_atoms` | دالة |
| `تشجنيت_موديل_ديناميكس_موليكولار_ديناميكس_وبير_تريانجولار_سيل` | `chgnet.model.dynamics.MolecularDynamics.upper_triangular_cell` | دالة |
| `تشجنيت_موديل_ديناميكس_يكواتيون_من_حالة` | `chgnet.model.dynamics.EquationOfState` | دالة |
| `تشجنيت_موديل_ديناميكس_يكواتيون_من_حالة_جلب_بولك_مودولوس` | `chgnet.model.dynamics.EquationOfState.get_bulk_modulus` | دالة |
| `تشجنيت_موديل_ديناميكس_يكواتيون_من_حالة_جلب_كومبريسيبيليتي` | `chgnet.model.dynamics.EquationOfState.get_compressibility` | دالة |
| `تشجنيت_موديل_ديناميكس_يكواتيون_من_حالة_فيت` | `chgnet.model.dynamics.EquationOfState.fit` | دالة |
| `تشجنيت_موديل_فونكتيونس_MLP` | `chgnet.model.functions.MLP` | دالة |
| `تشجنيت_موديل_فونكتيونس_MLP_فوروارد` | `chgnet.model.functions.MLP.forward` | دالة |
| `تشجنيت_موديل_فونكتيونس_اجريجات` | `chgnet.model.functions.aggregate` | دالة |
| `تشجنيت_موديل_فونكتيونس_جاتيد_MLP` | `chgnet.model.functions.GatedMLP` | دالة |
| `تشجنيت_موديل_فونكتيونس_جاتيد_MLP_فوروارد` | `chgnet.model.functions.GatedMLP.forward` | دالة |
| `تشجنيت_موديل_فونكتيونس_جد_اكتيفاتيون` | `chgnet.model.functions.find_activation` | دالة |
| `تشجنيت_موديل_فونكتيونس_جد_نورماليزاتيون` | `chgnet.model.functions.find_normalization` | دالة |
| `تشجنيت_موديل_فونكتيونس_سكاليد_سي_LU` | `chgnet.model.functions.ScaledSiLU` | دالة |
| `تشجنيت_موديل_فونكتيونس_سكاليد_سي_LU_فوروارد` | `chgnet.model.functions.ScaledSiLU.forward` | دالة |
| `تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف` | `chgnet.model.composition_model.AtomRef` | دالة |
| `تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_جلب_سيت_ينيرجيس` | `chgnet.model.composition_model.AtomRef.get_site_energies` | دالة |
| `تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_فوروارد` | `chgnet.model.composition_model.AtomRef.forward` | دالة |
| `تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_فيت` | `chgnet.model.composition_model.AtomRef.fit` | دالة |
| `تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_ينيتياليز_فروم` | `chgnet.model.composition_model.AtomRef.initialize_from` | دالة |
| `تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_ينيتياليز_فروم_MPF` | `chgnet.model.composition_model.AtomRef.initialize_from_MPF` | دالة |
| `تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_ينيتياليز_فروم_M_بترج` | `chgnet.model.composition_model.AtomRef.initialize_from_MPtrj` | دالة |
| `تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_ينيتياليز_فروم_مب_ر_2_سكان` | `chgnet.model.composition_model.AtomRef.initialize_from_mp_r2scan` | دالة |
| `تشجنيت_موديل_كومبوسيتيون_موديل_اتوم_ريف_ينيتياليز_فروم_نومبي` | `chgnet.model.composition_model.AtomRef.initialize_from_numpy` | دالة |
| `تشجنيت_موديل_كومبوسيتيون_موديل_كومبوسيتيون_موديل` | `chgnet.model.composition_model.CompositionModel` | دالة |
| `تشجنيت_موديل_كومبوسيتيون_موديل_كومبوسيتيون_موديل_فوروارد` | `chgnet.model.composition_model.CompositionModel.forward` | دالة |
| `تشجنيت_موديل_ليرس_اتوم_كونف` | `chgnet.model.layers.AtomConv` | دالة |
| `تشجنيت_موديل_ليرس_اتوم_كونف_فوروارد` | `chgnet.model.layers.AtomConv.forward` | دالة |
| `تشجنيت_موديل_ليرس_انجل_حدّث` | `chgnet.model.layers.AngleUpdate` | دالة |
| `تشجنيت_موديل_ليرس_انجل_حدّث_فوروارد` | `chgnet.model.layers.AngleUpdate.forward` | دالة |
| `تشجنيت_موديل_ليرس_بوند_كونف` | `chgnet.model.layers.BondConv` | دالة |
| `تشجنيت_موديل_ليرس_بوند_كونف_فوروارد` | `chgnet.model.layers.BondConv.forward` | دالة |
| `تشجنيت_موديل_ليرس_جراف_اتينتيون_اقرأ_اوت` | `chgnet.model.layers.GraphAttentionReadOut` | دالة |
| `تشجنيت_موديل_ليرس_جراف_اتينتيون_اقرأ_اوت_فوروارد` | `chgnet.model.layers.GraphAttentionReadOut.forward` | دالة |
| `تشجنيت_موديل_ليرس_جراف_بولينج` | `chgnet.model.layers.GraphPooling` | دالة |
| `تشجنيت_موديل_ليرس_جراف_بولينج_فوروارد` | `chgnet.model.layers.GraphPooling.forward` | دالة |
| `تشجنيت_موديل_موديل_CHG_نيت` | `chgnet.model.model.CHGNet` | دالة |
| `تشجنيت_موديل_موديل_CHG_نيت_اس_قاموس` | `chgnet.model.model.CHGNet.as_dict` | دالة |
| `تشجنيت_موديل_موديل_CHG_نيت_بريديكت_جراف` | `chgnet.model.model.CHGNet.predict_graph` | دالة |
| `تشجنيت_موديل_موديل_CHG_نيت_بريديكت_ستروكتور` | `chgnet.model.model.CHGNet.predict_structure` | دالة |
| `تشجنيت_موديل_موديل_CHG_نيت_توديكت` | `chgnet.model.model.CHGNet.todict` | دالة |
| `تشجنيت_موديل_موديل_CHG_نيت_حمّل` | `chgnet.model.model.CHGNet.load` | دالة |
| `تشجنيت_موديل_موديل_CHG_نيت_فروم_قاموس` | `chgnet.model.model.CHGNet.from_dict` | دالة |
| `تشجنيت_موديل_موديل_CHG_نيت_فروم_ملف` | `chgnet.model.model.CHGNet.from_file` | دالة |
| `تشجنيت_موديل_موديل_CHG_نيت_فوروارد` | `chgnet.model.model.CHGNet.forward` | دالة |
| `تشجنيت_موديل_موديل_باتشيد_جراف` | `chgnet.model.model.BatchedGraph` | دالة |
| `تشجنيت_موديل_موديل_باتشيد_جراف_فروم_جرافس` | `chgnet.model.model.BatchedGraph.from_graphs` | دالة |
| `تشجنيت_موديل_ينكوديرس_اتوم_يمبيدينج` | `chgnet.model.encoders.AtomEmbedding` | دالة |
| `تشجنيت_موديل_ينكوديرس_اتوم_يمبيدينج_فوروارد` | `chgnet.model.encoders.AtomEmbedding.forward` | دالة |
| `تشجنيت_موديل_ينكوديرس_انجل_ينكودير` | `chgnet.model.encoders.AngleEncoder` | دالة |
| `تشجنيت_موديل_ينكوديرس_انجل_ينكودير_فوروارد` | `chgnet.model.encoders.AngleEncoder.forward` | دالة |
| `تشجنيت_موديل_ينكوديرس_بوند_ينكودير` | `chgnet.model.encoders.BondEncoder` | دالة |
| `تشجنيت_موديل_ينكوديرس_بوند_ينكودير_فوروارد` | `chgnet.model.encoders.BondEncoder.forward` | دالة |
| `تشجنيت_وتيلس_فاسب_وتيلس_بارس_فاسب_دير` | `chgnet.utils.vasp_utils.parse_vasp_dir` | دالة |
| `تشجنيت_وتيلس_فاسب_وتيلس_سولف_تشارج_حسب_ماج` | `chgnet.utils.vasp_utils.solve_charge_by_mag` | دالة |
| `تشجنيت_وتيلس_كومون_وتيلس_اقرأ_جسون` | `chgnet.utils.common_utils.read_json` | دالة |
| `تشجنيت_وتيلس_كومون_وتيلس_اكتب_جسون` | `chgnet.utils.common_utils.write_json` | دالة |
| `تشجنيت_وتيلس_كومون_وتيلس_ديتيرمين_ديفيك` | `chgnet.utils.common_utils.determine_device` | دالة |
| `تشجنيت_وتيلس_كومون_وتيلس_كودا_ديفيسيس_مرتب_حسب_فري_ميم` | `chgnet.utils.common_utils.cuda_devices_sorted_by_free_mem` | دالة |
| `تشجنيت_وتيلس_كومون_وتيلس_ماي` | `chgnet.utils.common_utils.mae` | دالة |
| `تشجنيت_وتيلس_كومون_وتيلس_متوسط_ميتير` | `chgnet.utils.common_utils.AverageMeter` | دالة |
| `تشجنيت_وتيلس_كومون_وتيلس_متوسط_ميتير_حدّث` | `chgnet.utils.common_utils.AverageMeter.update` | دالة |
| `تشجنيت_وتيلس_كومون_وتيلس_متوسط_ميتير_ريسيت` | `chgnet.utils.common_utils.AverageMeter.reset` | دالة |
| `تشجنيت_وتيلس_كومون_وتيلس_مكدير` | `chgnet.utils.common_utils.mkdir` | دالة |
| `تشجنيت_ROOT` | `chgnet.ROOT` | ثابت |
| `تشجنيت_بيانات_داتاسيت_TYPE_تشيكينج` | `chgnet.data.dataset.TYPE_CHECKING` | ثابت |
| `تشجنيت_ترينير_ترينير_TYPE_تشيكينج` | `chgnet.trainer.trainer.TYPE_CHECKING` | ثابت |
| `تشجنيت_جراف_كريستالجراف_TYPE_تشيكينج` | `chgnet.graph.crystalgraph.TYPE_CHECKING` | ثابت |
| `تشجنيت_جراف_كونفيرتير_TYPE_تشيكينج` | `chgnet.graph.converter.TYPE_CHECKING` | ثابت |
| `تشجنيت_موديل_ديناميكس_TYPE_تشيكينج` | `chgnet.model.dynamics.TYPE_CHECKING` | ثابت |
| `تشجنيت_موديل_كومبوسيتيون_موديل_TYPE_تشيكينج` | `chgnet.model.composition_model.TYPE_CHECKING` | ثابت |
| `تشجنيت_موديل_موديل_TYPE_تشيكينج` | `chgnet.model.model.TYPE_CHECKING` | ثابت |
| `تشجنيت_وتيلس_فاسب_وتيلس_TYPE_تشيكينج` | `chgnet.utils.vasp_utils.TYPE_CHECKING` | ثابت |
