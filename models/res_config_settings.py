from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    # 左側：檢查時機選項（不檢查 / 警告 / 拒絕）
    CHECK_SELECTION = (
        ('none', '不檢查'),
        ('warn', '警告'),
        ('block', '拒絕'),
    )

    credit_check_so_save = fields.Selection(
        selection=CHECK_SELECTION,
        string='訂單存檔時',
        default='none',
        config_parameter='sale.credit_check_so_save',
    )
    credit_check_so_confirm = fields.Selection(
        selection=CHECK_SELECTION,
        string='訂單確認時',
        default='none',
        config_parameter='sale.credit_check_so_confirm',
    )
    credit_check_do_save = fields.Selection(
        selection=CHECK_SELECTION,
        string='銷貨單存檔時',
        default='block',
        config_parameter='sale.credit_check_do_save',
    )
    credit_check_do_validate = fields.Selection(
        selection=CHECK_SELECTION,
        string='銷貨單確認(驗證)時',
        default='block',
        config_parameter='sale.credit_check_do_validate',
    )
    credit_check_temp_confirm = fields.Selection(
        selection=CHECK_SELECTION,
        string='暫出單確認時',
        default='none',
        config_parameter='sale.credit_check_temp_confirm',
    )

    # 右側：信用計算權重比率 (%)
    credit_ratio_uncollected_note = fields.Float(
        string='未兌現應收票據比率',
        default=0.0,
        config_parameter='sale.credit_ratio_uncollected_note',
    )
    credit_ratio_receivable = fields.Float(
        string='應收帳款比率',
        default=100.0,
        config_parameter='sale.credit_ratio_receivable',
    )
    credit_ratio_unbilled_delivery = fields.Float(
        string='未結帳銷貨金額比率',
        default=100.0,
        config_parameter='sale.credit_ratio_unbilled_delivery',
    )
    credit_ratio_undelivered_so = fields.Float(
        string='未出貨訂單金額比率',
        default=100.0,
        config_parameter='sale.credit_ratio_undelivered_so',
    )
    credit_ratio_unreturned_temp = fields.Float(
        string='未歸還暫出金額比率',
        default=0.0,
        config_parameter='sale.credit_ratio_unreturned_temp',
    )