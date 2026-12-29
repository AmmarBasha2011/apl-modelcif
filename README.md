Last updated: 2026-12-07

# مكتبة modelcif للغة APL

مكتبة modelcif للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `modelcif`.

## التثبيت

```
عمار مكتبة تحميل modelcif
```

أو من داخل مشروعك:

```apl
استورد modelcif
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `modelcif`، فلازم تكون متسطبة:

```
pip install modelcif
```

## الكلمات اللي بتضيفها

**109 عنصراً عربياً** (الدوال: 109، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موديلسيف_اتوم_فيتور` | `modelcif.AtomFeature` | دالة |
| `موديلسيف_اسوسياتيد_CIF_ملف` | `modelcif.associated.CIFFile` | دالة |
| `موديلسيف_اسوسياتيد_QA_ميتريكس_ملف` | `modelcif.associated.QAMetricsFile` | دالة |
| `موديلسيف_اسوسياتيد_اضمم_ملف` | `modelcif.associated.ZipFile` | دالة |
| `موديلسيف_اسوسياتيد_ريبوسيتوري` | `modelcif.associated.Repository` | دالة |
| `موديلسيف_اسوسياتيد_ريبوسيتوري_جلب_ورل` | `modelcif.associated.Repository.get_url` | دالة |
| `موديلسيف_اسوسياتيد_لوكال_بيرويس_QA_سكوريس_ملف` | `modelcif.associated.LocalPairwiseQAScoresFile` | دالة |
| `موديلسيف_اسوسياتيد_ملف` | `modelcif.associated.File` | دالة |
| `موديلسيف_اليجنمينت_H_هبليتس_E_قيمة` | `modelcif.alignment.HHblitsEValue` | دالة |
| `موديلسيف_اليجنمينت_اليجنمينت_نمط` | `modelcif.alignment.AlignmentMode` | دالة |
| `موديلسيف_اليجنمينت_اليجنمينت_نوع` | `modelcif.alignment.AlignmentType` | دالة |
| `موديلسيف_اليجنمينت_اليجنيد_بوسيتيونس_يدينتيتي` | `modelcif.alignment.AlignedPositionsIdentity` | دالة |
| `موديلسيف_اليجنمينت_اليجنيد_ريسيدوي_أزواج_يدينتيتي` | `modelcif.alignment.AlignedResiduePairsIdentity` | دالة |
| `موديلسيف_اليجنمينت_بلاست_قيمة` | `modelcif.alignment.BLASTEValue` | دالة |
| `موديلسيف_اليجنمينت_بيرويس` | `modelcif.alignment.Pairwise` | دالة |
| `موديلسيف_اليجنمينت_جلوبال` | `modelcif.alignment.Global` | دالة |
| `موديلسيف_اليجنمينت_زوج` | `modelcif.alignment.Pair` | دالة |
| `موديلسيف_اليجنمينت_سكور` | `modelcif.alignment.Score` | دالة |
| `موديلسيف_اليجنمينت_شورتير_تسلسل_يدينتيتي` | `modelcif.alignment.ShorterSequenceIdentity` | دالة |
| `موديلسيف_اليجنمينت_لوكال` | `modelcif.alignment.Local` | دالة |
| `موديلسيف_اليجنمينت_متوسط_تسلسل_يدينتيتي` | `modelcif.alignment.MeanSequenceIdentity` | دالة |
| `موديلسيف_اليجنمينت_مولتيبل` | `modelcif.alignment.Multiple` | دالة |
| `موديلسيف_اليجنمينت_يدينتيتي` | `modelcif.alignment.Identity` | دالة |
| `موديلسيف_بروتوكول_باكبون_جينيراتيون_ستيب` | `modelcif.protocol.BackboneGenerationStep` | دالة |
| `موديلسيف_بروتوكول_بروتوكول` | `modelcif.protocol.Protocol` | دالة |
| `موديلسيف_بروتوكول_تارجيت_تيمبلات_اليجنمينت_ستيب` | `modelcif.protocol.TargetTemplateAlignmentStep` | دالة |
| `موديلسيف_بروتوكول_تسلسل_ديسيجن_ستيب` | `modelcif.protocol.SequenceDesignStep` | دالة |
| `موديلسيف_بروتوكول_تيمبلات_سيرتش_ستيب` | `modelcif.protocol.TemplateSearchStep` | دالة |
| `موديلسيف_بروتوكول_تيمبلات_سيليكتيون_ستيب` | `modelcif.protocol.TemplateSelectionStep` | دالة |
| `موديلسيف_بروتوكول_ستروكتور_فاليداتيون_ستيب` | `modelcif.protocol.StructureValidationStep` | دالة |
| `موديلسيف_بروتوكول_ستيب` | `modelcif.protocol.Step` | دالة |
| `موديلسيف_بروتوكول_كونتاكت_بريديكتيون_ستيب` | `modelcif.protocol.ContactPredictionStep` | دالة |
| `موديلسيف_بروتوكول_كويفولوتيون_MSA_ستيب` | `modelcif.protocol.CoevolutionMSAStep` | دالة |
| `موديلسيف_بروتوكول_موديل_اسيسمينت_ستيب` | `modelcif.protocol.ModelAssessmentStep` | دالة |
| `موديلسيف_بروتوكول_موديل_ريفينيمينت_ستيب` | `modelcif.protocol.ModelRefinementStep` | دالة |
| `موديلسيف_بروتوكول_موديل_سيليكتيون_ستيب` | `modelcif.protocol.ModelSelectionStep` | دالة |
| `موديلسيف_بروتوكول_موديلينج_ستيب` | `modelcif.protocol.ModelingStep` | دالة |
| `موديلسيف_بروتوكول_يكسبيريمينتال_فاليداتيون_ستيب` | `modelcif.protocol.ExperimentalValidationStep` | دالة |
| `موديلسيف_بروتوكول_ينيرجي_يستيمات_ستيب` | `modelcif.protocol.EnergyEstimateStep` | دالة |
| `موديلسيف_بولي_ريسيدوي_فيتور` | `modelcif.PolyResidueFeature` | دالة |
| `موديلسيف_بيانات_بيانات` | `modelcif.data.Data` | دالة |
| `موديلسيف_بيانات_بيانات_جمّع` | `modelcif.data.DataGroup` | دالة |
| `موديلسيف_ترانسفورماتيون` | `modelcif.Transformation` | دالة |
| `موديلسيف_ترانسفورماتيون_يدينتيتي` | `modelcif.Transformation.identity` | دالة |
| `موديلسيف_تيمبلات` | `modelcif.Template` | دالة |
| `موديلسيف_تيمبلات_اتوم` | `modelcif.TemplateAtom` | دالة |
| `موديلسيف_تيمبلات_سيجمينت` | `modelcif.TemplateSegment` | دالة |
| `موديلسيف_داتاباس` | `modelcif.Database` | دالة |
| `موديلسيف_دومبير_اكتب` | `modelcif.dumper.write` | دالة |
| `موديلسيف_دومبير_موديل_CIF_فاريانت` | `modelcif.dumper.ModelCIFVariant` | دالة |
| `موديلسيف_دومبير_موديل_CIF_فاريانت_جلب_دومبيرس` | `modelcif.dumper.ModelCIFVariant.get_dumpers` | دالة |
| `موديلسيف_دومبير_موديل_CIF_فاريانت_جلب_سيستيم_وريتير` | `modelcif.dumper.ModelCIFVariant.get_system_writer` | دالة |
| `موديلسيف_ديسكريبتور_IUPAC_اسم` | `modelcif.descriptor.IUPACName` | دالة |
| `موديلسيف_ديسكريبتور_بوب_تشيم_CID` | `modelcif.descriptor.PubChemCID` | دالة |
| `موديلسيف_ديسكريبتور_ديسكريبتور` | `modelcif.descriptor.Descriptor` | دالة |
| `موديلسيف_ديسكريبتور_كانونيكال_سميليس` | `modelcif.descriptor.CanonicalSMILES` | دالة |
| `موديلسيف_ديسكريبتور_يسوميريك_سميليس` | `modelcif.descriptor.IsomericSMILES` | دالة |
| `موديلسيف_ديسكريبتور_ين_تش_I` | `modelcif.descriptor.InChI` | دالة |
| `موديلسيف_ديسكريبتور_ين_تش_I_مفتاح` | `modelcif.descriptor.InChIKey` | دالة |
| `موديلسيف_ريدير_اقرأ` | `modelcif.reader.read` | دالة |
| `موديلسيف_ريدير_موديل_CIF_فاريانت` | `modelcif.reader.ModelCIFVariant` | دالة |
| `موديلسيف_ريدير_موديل_CIF_فاريانت_جلب_اوديت_كونفورم_هاندلير` | `modelcif.reader.ModelCIFVariant.get_audit_conform_handler` | دالة |
| `موديلسيف_ريدير_موديل_CIF_فاريانت_جلب_هاندليرس` | `modelcif.reader.ModelCIFVariant.get_handlers` | دالة |
| `موديلسيف_ريفيرينك_PDB` | `modelcif.reference.PDB` | دالة |
| `موديلسيف_ريفيرينك_الفا_فولد_DB` | `modelcif.reference.AlphaFoldDB` | دالة |
| `موديلسيف_ريفيرينك_بوب_تشيم` | `modelcif.reference.PubChem` | دالة |
| `موديلسيف_ريفيرينك_تارجيت_ريفيرينك` | `modelcif.reference.TargetReference` | دالة |
| `موديلسيف_ريفيرينك_تيمبلات_ريفيرينك` | `modelcif.reference.TemplateReference` | دالة |
| `موديلسيف_ريفيرينك_داتاباس` | `modelcif.ReferenceDatabase` | دالة |
| `موديلسيف_ريفيرينك_وني_بروت` | `modelcif.reference.UniProt` | دالة |
| `موديلسيف_سوفتوار_باراميتير` | `modelcif.SoftwareParameter` | دالة |
| `موديلسيف_سوفتوار_جمّع` | `modelcif.SoftwareGroup` | دالة |
| `موديلسيف_سوفتوار_ويث_باراميتيرس` | `modelcif.SoftwareWithParameters` | دالة |
| `موديلسيف_سيستيم` | `modelcif.System` | دالة |
| `موديلسيف_فيتور` | `modelcif.Feature` | دالة |
| `موديلسيف_قا_متري_PAE` | `modelcif.qa_metric.PAE` | دالة |
| `موديلسيف_قا_متري_PLDDT` | `modelcif.qa_metric.PLDDT` | دالة |
| `موديلسيف_قا_متري_PLDDT_إلى_بوليمير` | `modelcif.qa_metric.PLDDTToPolymer` | دالة |
| `موديلسيف_قا_متري_PLDDT_كل_اتوم` | `modelcif.qa_metric.PLDDTAllAtom` | دالة |
| `موديلسيف_قا_متري_PLDDT_كل_اتوم_01` | `modelcif.qa_metric.PLDDTAllAtom01` | دالة |
| `موديلسيف_قا_متري_PTM` | `modelcif.qa_metric.PTM` | دالة |
| `موديلسيف_قا_متري_Z_سكور` | `modelcif.qa_metric.ZScore` | دالة |
| `موديلسيف_قا_متري_بلدت01` | `modelcif.qa_metric.PLDDT01` | دالة |
| `موديلسيف_قا_متري_بولين` | `modelcif.qa_metric.Boolean` | دالة |
| `موديلسيف_قا_متري_جلوبال` | `modelcif.qa_metric.Global` | دالة |
| `موديلسيف_قا_متري_ديستانك` | `modelcif.qa_metric.Distance` | دالة |
| `موديلسيف_قا_متري_ديهيدرال` | `modelcif.qa_metric.Dihedral` | دالة |
| `موديلسيف_قا_متري_فيتور` | `modelcif.qa_metric.Feature` | دالة |
| `موديلسيف_قا_متري_فيتور_بيرويس` | `modelcif.qa_metric.FeaturePairwise` | دالة |
| `موديلسيف_قا_متري_كونتاكت_بروبابيليتي` | `modelcif.qa_metric.ContactProbability` | دالة |
| `موديلسيف_قا_متري_لوكال` | `modelcif.qa_metric.Local` | دالة |
| `موديلسيف_قا_متري_لوكال_بيرويس` | `modelcif.qa_metric.LocalPairwise` | دالة |
| `موديلسيف_قا_متري_متري_نمط` | `modelcif.qa_metric.MetricMode` | دالة |
| `موديلسيف_قا_متري_متري_نوع` | `modelcif.qa_metric.MetricType` | دالة |
| `موديلسيف_قا_متري_نورماليزيد_سكور` | `modelcif.qa_metric.NormalizedScore` | دالة |
| `موديلسيف_قا_متري_يب_TM` | `modelcif.qa_metric.IpTM` | دالة |
| `موديلسيف_قا_متري_ينيرجي` | `modelcif.qa_metric.Energy` | دالة |
| `موديلسيف_كوستوم_تيمبلات` | `modelcif.CustomTemplate` | دالة |
| `موديلسيف_موديل_اب_ينيتيو_موديل` | `modelcif.model.AbInitioModel` | دالة |
| `موديلسيف_موديل_موديل` | `modelcif.model.Model` | دالة |
| `موديلسيف_موديل_موديل_أضف_اتوم` | `modelcif.model.Model.add_atom` | دالة |
| `موديلسيف_موديل_موديل_جلب_اتومس` | `modelcif.model.Model.get_atoms` | دالة |
| `موديلسيف_موديل_نوت_موديليد_ريسيدوي_مدى` | `modelcif.model.NotModeledResidueRange` | دالة |
| `موديلسيف_موديل_هومولوجي_موديل` | `modelcif.model.HomologyModel` | دالة |
| `موديلسيف_نون_بوليمير_فروم_تيمبلات` | `modelcif.NonPolymerFromTemplate` | دالة |
| `موديلسيف_وتيل_ماك_مسيف_أضف_موديلسيف_معلومات` | `modelcif.util.make_mmcif.add_modelcif_info` | دالة |
| `موديلسيف_وتيل_ماك_مسيف_جلب_ارجس` | `modelcif.util.make_mmcif.get_args` | دالة |
| `موديلسيف_وتيل_ماك_مسيف_مين` | `modelcif.util.make_mmcif.main` | دالة |
| `موديلسيف_ينتيتي_ينستانك_فيتور` | `modelcif.EntityInstanceFeature` | دالة |
