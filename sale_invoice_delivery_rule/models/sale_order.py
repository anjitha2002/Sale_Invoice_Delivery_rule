from odoo import models, fields, api


class SaleOrder(models.Model):
    _inherit = "sale.order"

    invoice_policy_rule = fields.Selection(
        [
            ('allow_anytime', 'Allow invoice anytime'),
            ('only_full_delivery', 'Allow invoice only after full delivery'),
            ('only_delivered_qty', 'Allow invoice only for delivered quantity'),
        ],
        string="Invoice Policy Rule",
        default='allow_anytime',
        tracking=True,
    )

    show_invoice_warning = fields.Boolean(

        string="Show Invoice Warning",compute="_compute_show_invoice_warning",
    )

    @api.depends(
        'invoice_policy_rule',
        'order_line.qty_delivered',
        'order_line.product_uom_qty'
    )
    def _compute_show_invoice_warning(self):
        for order in self:
            show = False

            if order.invoice_policy_rule == 'only_full_delivery':
                show = any(
                    line.qty_delivered < line.product_uom_qty
                    for line in order.order_line)

            elif order.invoice_policy_rule == 'only_delivered_qty':
                show = all(
                    line.qty_delivered == 0
                    for line in order.order_line)

            order.show_invoice_warning = show

    def _get_invoiceable_lines(self, final=False):
        lines = super()._get_invoiceable_lines(final=final)

        for order in self:

            if order.invoice_policy_rule == 'only_full_delivery':
                if any(
                        line.qty_delivered < line.product_uom_qty
                        for line in order.order_line
                ):
                    order.show_invoice_warning = True
                    return self.env['sale.order.line']

            if order.invoice_policy_rule == 'only_delivered_qty':
                delivered_lines = lines.filtered(lambda l: l.qty_delivered > 0)
                if not delivered_lines:
                    order.show_invoice_warning = True
                return delivered_lines

        return lines

