"""مولّد تلقائياً — مكتبة modelcif لـ APL.

مكتبة modelcif للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية modelcif، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MODELCIF_FUNCS = {
    "موديلسيف_اتوم_فيتور": "modelcif.AtomFeature",
    "موديلسيف_اسوسياتيد_CIF_ملف": "modelcif.associated.CIFFile",
    "موديلسيف_اسوسياتيد_QA_ميتريكس_ملف": "modelcif.associated.QAMetricsFile",
    "موديلسيف_اسوسياتيد_اضمم_ملف": "modelcif.associated.ZipFile",
    "موديلسيف_اسوسياتيد_ريبوسيتوري": "modelcif.associated.Repository",
    "موديلسيف_اسوسياتيد_ريبوسيتوري_جلب_ورل": "modelcif.associated.Repository.get_url",
    "موديلسيف_اسوسياتيد_لوكال_بيرويس_QA_سكوريس_ملف": "modelcif.associated.LocalPairwiseQAScoresFile",
    "موديلسيف_اسوسياتيد_ملف": "modelcif.associated.File",
    "موديلسيف_اليجنمينت_H_هبليتس_E_قيمة": "modelcif.alignment.HHblitsEValue",
    "موديلسيف_اليجنمينت_اليجنمينت_نمط": "modelcif.alignment.AlignmentMode",
    "موديلسيف_اليجنمينت_اليجنمينت_نوع": "modelcif.alignment.AlignmentType",
    "موديلسيف_اليجنمينت_اليجنيد_بوسيتيونس_يدينتيتي": "modelcif.alignment.AlignedPositionsIdentity",
    "موديلسيف_اليجنمينت_اليجنيد_ريسيدوي_أزواج_يدينتيتي": "modelcif.alignment.AlignedResiduePairsIdentity",
    "موديلسيف_اليجنمينت_بلاست_قيمة": "modelcif.alignment.BLASTEValue",
    "موديلسيف_اليجنمينت_بيرويس": "modelcif.alignment.Pairwise",
    "موديلسيف_اليجنمينت_جلوبال": "modelcif.alignment.Global",
    "موديلسيف_اليجنمينت_زوج": "modelcif.alignment.Pair",
    "موديلسيف_اليجنمينت_سكور": "modelcif.alignment.Score",
    "موديلسيف_اليجنمينت_شورتير_تسلسل_يدينتيتي": "modelcif.alignment.ShorterSequenceIdentity",
    "موديلسيف_اليجنمينت_لوكال": "modelcif.alignment.Local",
    "موديلسيف_اليجنمينت_متوسط_تسلسل_يدينتيتي": "modelcif.alignment.MeanSequenceIdentity",
    "موديلسيف_اليجنمينت_مولتيبل": "modelcif.alignment.Multiple",
    "موديلسيف_اليجنمينت_يدينتيتي": "modelcif.alignment.Identity",
    "موديلسيف_بروتوكول_باكبون_جينيراتيون_ستيب": "modelcif.protocol.BackboneGenerationStep",
    "موديلسيف_بروتوكول_بروتوكول": "modelcif.protocol.Protocol",
    "موديلسيف_بروتوكول_تارجيت_تيمبلات_اليجنمينت_ستيب": "modelcif.protocol.TargetTemplateAlignmentStep",
    "موديلسيف_بروتوكول_تسلسل_ديسيجن_ستيب": "modelcif.protocol.SequenceDesignStep",
    "موديلسيف_بروتوكول_تيمبلات_سيرتش_ستيب": "modelcif.protocol.TemplateSearchStep",
    "موديلسيف_بروتوكول_تيمبلات_سيليكتيون_ستيب": "modelcif.protocol.TemplateSelectionStep",
    "موديلسيف_بروتوكول_ستروكتور_فاليداتيون_ستيب": "modelcif.protocol.StructureValidationStep",
    "موديلسيف_بروتوكول_ستيب": "modelcif.protocol.Step",
    "موديلسيف_بروتوكول_كونتاكت_بريديكتيون_ستيب": "modelcif.protocol.ContactPredictionStep",
    "موديلسيف_بروتوكول_كويفولوتيون_MSA_ستيب": "modelcif.protocol.CoevolutionMSAStep",
    "موديلسيف_بروتوكول_موديل_اسيسمينت_ستيب": "modelcif.protocol.ModelAssessmentStep",
    "موديلسيف_بروتوكول_موديل_ريفينيمينت_ستيب": "modelcif.protocol.ModelRefinementStep",
    "موديلسيف_بروتوكول_موديل_سيليكتيون_ستيب": "modelcif.protocol.ModelSelectionStep",
    "موديلسيف_بروتوكول_موديلينج_ستيب": "modelcif.protocol.ModelingStep",
    "موديلسيف_بروتوكول_يكسبيريمينتال_فاليداتيون_ستيب": "modelcif.protocol.ExperimentalValidationStep",
    "موديلسيف_بروتوكول_ينيرجي_يستيمات_ستيب": "modelcif.protocol.EnergyEstimateStep",
    "موديلسيف_بولي_ريسيدوي_فيتور": "modelcif.PolyResidueFeature",
    "موديلسيف_بيانات_بيانات": "modelcif.data.Data",
    "موديلسيف_بيانات_بيانات_جمّع": "modelcif.data.DataGroup",
    "موديلسيف_ترانسفورماتيون": "modelcif.Transformation",
    "موديلسيف_ترانسفورماتيون_يدينتيتي": "modelcif.Transformation.identity",
    "موديلسيف_تيمبلات": "modelcif.Template",
    "موديلسيف_تيمبلات_اتوم": "modelcif.TemplateAtom",
    "موديلسيف_تيمبلات_سيجمينت": "modelcif.TemplateSegment",
    "موديلسيف_داتاباس": "modelcif.Database",
    "موديلسيف_دومبير_اكتب": "modelcif.dumper.write",
    "موديلسيف_دومبير_موديل_CIF_فاريانت": "modelcif.dumper.ModelCIFVariant",
    "موديلسيف_دومبير_موديل_CIF_فاريانت_جلب_دومبيرس": "modelcif.dumper.ModelCIFVariant.get_dumpers",
    "موديلسيف_دومبير_موديل_CIF_فاريانت_جلب_سيستيم_وريتير": "modelcif.dumper.ModelCIFVariant.get_system_writer",
    "موديلسيف_ديسكريبتور_IUPAC_اسم": "modelcif.descriptor.IUPACName",
    "موديلسيف_ديسكريبتور_بوب_تشيم_CID": "modelcif.descriptor.PubChemCID",
    "موديلسيف_ديسكريبتور_ديسكريبتور": "modelcif.descriptor.Descriptor",
    "موديلسيف_ديسكريبتور_كانونيكال_سميليس": "modelcif.descriptor.CanonicalSMILES",
    "موديلسيف_ديسكريبتور_يسوميريك_سميليس": "modelcif.descriptor.IsomericSMILES",
    "موديلسيف_ديسكريبتور_ين_تش_I": "modelcif.descriptor.InChI",
    "موديلسيف_ديسكريبتور_ين_تش_I_مفتاح": "modelcif.descriptor.InChIKey",
    "موديلسيف_ريدير_اقرأ": "modelcif.reader.read",
    "موديلسيف_ريدير_موديل_CIF_فاريانت": "modelcif.reader.ModelCIFVariant",
    "موديلسيف_ريدير_موديل_CIF_فاريانت_جلب_اوديت_كونفورم_هاندلير": "modelcif.reader.ModelCIFVariant.get_audit_conform_handler",
    "موديلسيف_ريدير_موديل_CIF_فاريانت_جلب_هاندليرس": "modelcif.reader.ModelCIFVariant.get_handlers",
    "موديلسيف_ريفيرينك_PDB": "modelcif.reference.PDB",
    "موديلسيف_ريفيرينك_الفا_فولد_DB": "modelcif.reference.AlphaFoldDB",
    "موديلسيف_ريفيرينك_بوب_تشيم": "modelcif.reference.PubChem",
    "موديلسيف_ريفيرينك_تارجيت_ريفيرينك": "modelcif.reference.TargetReference",
    "موديلسيف_ريفيرينك_تيمبلات_ريفيرينك": "modelcif.reference.TemplateReference",
    "موديلسيف_ريفيرينك_داتاباس": "modelcif.ReferenceDatabase",
    "موديلسيف_ريفيرينك_وني_بروت": "modelcif.reference.UniProt",
    "موديلسيف_سوفتوار_باراميتير": "modelcif.SoftwareParameter",
    "موديلسيف_سوفتوار_جمّع": "modelcif.SoftwareGroup",
    "موديلسيف_سوفتوار_ويث_باراميتيرس": "modelcif.SoftwareWithParameters",
    "موديلسيف_سيستيم": "modelcif.System",
    "موديلسيف_فيتور": "modelcif.Feature",
    "موديلسيف_قا_متري_PAE": "modelcif.qa_metric.PAE",
    "موديلسيف_قا_متري_PLDDT": "modelcif.qa_metric.PLDDT",
    "موديلسيف_قا_متري_PLDDT_إلى_بوليمير": "modelcif.qa_metric.PLDDTToPolymer",
    "موديلسيف_قا_متري_PLDDT_كل_اتوم": "modelcif.qa_metric.PLDDTAllAtom",
    "موديلسيف_قا_متري_PLDDT_كل_اتوم_01": "modelcif.qa_metric.PLDDTAllAtom01",
    "موديلسيف_قا_متري_PTM": "modelcif.qa_metric.PTM",
    "موديلسيف_قا_متري_Z_سكور": "modelcif.qa_metric.ZScore",
    "موديلسيف_قا_متري_بلدت01": "modelcif.qa_metric.PLDDT01",
    "موديلسيف_قا_متري_بولين": "modelcif.qa_metric.Boolean",
    "موديلسيف_قا_متري_جلوبال": "modelcif.qa_metric.Global",
    "موديلسيف_قا_متري_ديستانك": "modelcif.qa_metric.Distance",
    "موديلسيف_قا_متري_ديهيدرال": "modelcif.qa_metric.Dihedral",
    "موديلسيف_قا_متري_فيتور": "modelcif.qa_metric.Feature",
    "موديلسيف_قا_متري_فيتور_بيرويس": "modelcif.qa_metric.FeaturePairwise",
    "موديلسيف_قا_متري_كونتاكت_بروبابيليتي": "modelcif.qa_metric.ContactProbability",
    "موديلسيف_قا_متري_لوكال": "modelcif.qa_metric.Local",
    "موديلسيف_قا_متري_لوكال_بيرويس": "modelcif.qa_metric.LocalPairwise",
    "موديلسيف_قا_متري_متري_نمط": "modelcif.qa_metric.MetricMode",
    "موديلسيف_قا_متري_متري_نوع": "modelcif.qa_metric.MetricType",
    "موديلسيف_قا_متري_نورماليزيد_سكور": "modelcif.qa_metric.NormalizedScore",
    "موديلسيف_قا_متري_يب_TM": "modelcif.qa_metric.IpTM",
    "موديلسيف_قا_متري_ينيرجي": "modelcif.qa_metric.Energy",
    "موديلسيف_كوستوم_تيمبلات": "modelcif.CustomTemplate",
    "موديلسيف_موديل_اب_ينيتيو_موديل": "modelcif.model.AbInitioModel",
    "موديلسيف_موديل_موديل": "modelcif.model.Model",
    "موديلسيف_موديل_موديل_أضف_اتوم": "modelcif.model.Model.add_atom",
    "موديلسيف_موديل_موديل_جلب_اتومس": "modelcif.model.Model.get_atoms",
    "موديلسيف_موديل_نوت_موديليد_ريسيدوي_مدى": "modelcif.model.NotModeledResidueRange",
    "موديلسيف_موديل_هومولوجي_موديل": "modelcif.model.HomologyModel",
    "موديلسيف_نون_بوليمير_فروم_تيمبلات": "modelcif.NonPolymerFromTemplate",
    "موديلسيف_وتيل_ماك_مسيف_أضف_موديلسيف_معلومات": "modelcif.util.make_mmcif.add_modelcif_info",
    "موديلسيف_وتيل_ماك_مسيف_جلب_ارجس": "modelcif.util.make_mmcif.get_args",
    "موديلسيف_وتيل_ماك_مسيف_مين": "modelcif.util.make_mmcif.main",
    "موديلسيف_ينتيتي_ينستانك_فيتور": "modelcif.EntityInstanceFeature",
}

MODELCIF_CONSTS = {
}

IMPORT_MODULES = ['modelcif', 'modelcif.alignment', 'modelcif.associated', 'modelcif.data', 'modelcif.descriptor', 'modelcif.dumper', 'modelcif.model', 'modelcif.protocol', 'modelcif.qa_metric', 'modelcif.reader', 'modelcif.reference', 'modelcif.util.make_mmcif']
IMPORT_CHECK = r"(?<![\w.])(?:modelcif)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MODELCIF_HELP = [
    "# modelcif - مكتبة modelcif للغة APL",
]

_MODELCIF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _modelcif_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MODELCIF_CONSTS:
        return MODELCIF_CONSTS[word]
    if word in MODELCIF_FUNCS:
        return MODELCIF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MODELCIF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MODELCIF_TOKEN.sub(_modelcif_replace, text)
