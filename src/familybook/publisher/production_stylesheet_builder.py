from familybook.production.printer_marks import resolve_printer_marks


class ProductionStylesheetBuilder:
    """
    Build renderer-facing CSS from the installed
    Production Profile.
    """

    def build(
        self,
        production_profile,
    ) -> str:

        if production_profile is None:
            return ""

        values_by_code = {
            value.code: value
            for value in production_profile.values
        }

        bleed_codes = (
            "BLEED_TOP",
            "BLEED_RIGHT",
            "BLEED_BOTTOM",
            "BLEED_LEFT",
        )

        bleed_values = tuple(
            values_by_code.get(code)
            for code in bleed_codes
        )

        declarations = []
        if all(value is not None for value in bleed_values):
            bleed = tuple(value.value_decimal for value in bleed_values)
            if all(value is not None for value in bleed):
                declarations.append(
                    f"bleed:{bleed[0]}mm {bleed[1]}mm "
                    f"{bleed[2]}mm {bleed[3]}mm;"
                )

        marks = values_by_code.get("PRINTER_MARKS")
        if marks is not None:
            configuration = resolve_printer_marks(marks.value_text)
            if configuration is not None:
                declarations.append(f"marks:{configuration.css_value};")

        return "@page{" + "".join(declarations) + "}" if declarations else ""
