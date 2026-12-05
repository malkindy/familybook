"""
Family Book Layout Subsystem

Chart Area Calculator

Calculates the drawable chart area from
Theme-provided page and chart geometry parameters.
"""

from familybook.layout.geometry.chart_area import (
    EffectivePageSize,
    ChartArea,
    MarginArea,
    HeaderArea,
    FooterArea,
)


class ChartAreaCalculator:
    """
    Calculate the physical area available for
    family-tree chart placement.
    """

    def calculate_margin_area(
        self,
        page_width: float,
        page_height: float,
        orientation: str,
        page_side: str,
        margin_top: float,
        margin_bottom: float,
        margin_inside: float,
        margin_outside: float,
    ) -> MarginArea:
        """
        Calculate the physical page area remaining
        after page margins are applied.
        """

        page_size = self.effective_page_size(
            page_width=page_width,
            page_height=page_height,
            orientation=orientation,
        )

        effective_width = (
            page_size.width
        )

        effective_height = (
            page_size.height
        )

        page_side = page_side.upper()

        if page_side == "LEFT":

            margin_left = margin_outside
            margin_right = margin_inside

        elif page_side == "RIGHT":

            margin_left = margin_inside
            margin_right = margin_outside

        else:

            raise ValueError(
                f"Unsupported page side: "
                f"{page_side}"
            )

        return MarginArea(
            x=margin_left,
            y=margin_top,
            width=(
                effective_width
                - margin_left
                - margin_right
            ),
            height=(
                effective_height
                - margin_top
                - margin_bottom
            ),
        )

    def calculate_header_area(
        self,
        margin_area: MarginArea,
        header_height: float,
    ) -> HeaderArea:
        """
        Calculate the reserved header area within
        the page margin area.
        """

        return HeaderArea(
            x=margin_area.x,
            y=margin_area.y,
            width=margin_area.width,
            height=header_height,
        )

    def calculate_footer_area(
        self,
        margin_area: MarginArea,
        footer_height: float,
    ) -> FooterArea:
        """
        Calculate the reserved footer area within
        the page margin area.
        """

        return FooterArea(
            x=margin_area.x,
            y=(
                margin_area.y
                + margin_area.height
                - footer_height
            ),
            width=margin_area.width,
            height=footer_height,
        )

    def calculate(
        self,
        page_width: float,
        page_height: float,
        orientation: str,
        page_side: str,
        margin_top: float,
        margin_bottom: float,
        margin_inside: float,
        margin_outside: float,
        header_height: float,
        footer_height: float,
        content_padding: float,
        chart_margin_top: float,
        chart_margin_bottom: float,
        chart_margin_left: float,
        chart_margin_right: float,
        chart_padding_top: float,
        chart_padding_bottom: float,
        chart_padding_left: float,
        chart_padding_right: float,
    ) -> ChartArea:
        """
        Calculate the final drawable Chart Area.

        Theme page dimensions represent canonical
        physical page dimensions. Landscape
        orientation swaps the effective dimensions.
        """

        page_size = self.effective_page_size(
            page_width=page_width,
            page_height=page_height,
            orientation=orientation,
        )

        effective_width = (
            page_size.width
        )

        effective_height = (
            page_size.height
        )

        page_side = page_side.upper()

        if page_side == "LEFT":

            margin_left = margin_outside
            margin_right = margin_inside

        elif page_side == "RIGHT":

            margin_left = margin_inside
            margin_right = margin_outside

        else:

            raise ValueError(
                f"Unsupported page side: {page_side}"
            )

        x = (
            margin_left
            + content_padding
            + chart_margin_left
            + chart_padding_left
        )

        y = (
            margin_top
            + header_height
            + content_padding
            + chart_margin_top
            + chart_padding_top
        )

        width = (
            effective_width
            - margin_left
            - margin_right
            - (2 * content_padding)
            - chart_margin_left
            - chart_margin_right
            - chart_padding_left
            - chart_padding_right
        )

        height = (
            effective_height
            - margin_top
            - margin_bottom
            - header_height
            - footer_height
            - (2 * content_padding)
            - chart_margin_top
            - chart_margin_bottom
            - chart_padding_top
            - chart_padding_bottom
        )

        return ChartArea(
            x=x,
            y=y,
            width=width,
            height=height,
        )

    def effective_page_size(
        self,
        page_width: float,
        page_height: float,
        orientation: str,
    ) -> EffectivePageSize:
        """
        Return effective physical page dimensions after
        applying the configured orientation.
        """

        if orientation.upper() == "LANDSCAPE":

            return EffectivePageSize(
                width=page_height,
                height=page_width,
            )

        if orientation.upper() == "PORTRAIT":

            return EffectivePageSize(
                width=page_width,
                height=page_height,
            )

        raise ValueError(
            f"Unsupported page orientation: "
            f"{orientation}"
        )
