def assign_category(title: str) -> str:
    title_lower = title.lower()
    
    # Basics
    if any(kw in title_lower for kw in ["что такое", "всё о 3d-печати", "для чайников", "faq", "справочник", "как собрать"]):
        return "basics"
    
    # Technologies
    if any(kw in title_lower for kw in ["fdm", "sla", "sls", "slm", "shs", "lom", "ebm", "dmls", "ebf", "mjm", "cjp", "dlp", "3dp", "sdl"]):
        return "technologies"
    
    # Materials
    if any(kw in title_lower for kw in ["pla", "abs", "pva", "pet", "нейлон", "laywoo", "ninjaflex", "laybrick", "фотополимер", "полистирол", "поликарбонат", "расходные материалы"]):
        return "materials"
    
    # Equipment
    if any(kw in title_lower for kw in ["3d-принтер", "3d-ручка", "экструдер"]):
        return "equipment"
    
    # Software
    if any(kw in title_lower for kw in ["cura", "repetier-host", "обработка моделей", "программа", "софт"]):
        return "software"
    
    # Tips & Defects
    if any(kw in title_lower for kw in ["деформация", "засор", "удешевление", "проблемы печати", "как выбрать филамент"]):
        return "defects"
    
    return "basics"