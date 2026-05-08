from odoo import models, fields, api, _

class TechRating(models.Model):
    _name = 'tech.rating'
    _description = 'Calificación del Equipo'

    equipment_id = fields.Many2one(
        'tech.equipment',
        string='Equipo',
        required=True,
    )

    evaluated_by_id = fields.Many2one(
        'res.users',
        string='Evaluador',
        required=True,
        default=lambda self: self.env.user,
    )

    rating_date = fields.Date(
        string='Fecha de Valoración',
        default= fields.Date.context_today,
    )

    rating = fields.Selection([
        ('0', 'Malo'),
        ('1', 'Bueno'),
        ('2', 'Excelente'),
    ], string='Calificación', default='1', required=True)

    is_recommended = fields.Boolean(
        string='Recomendado',
        compute='_compute_is_recommended',
    )

    active = fields.Boolean(
        string='Activo',
        default=True
    )

    name = fields.Char(
        string='Descripción',
        cumpute='_compute_name'
    )

    @api.depends('rating')
    def _compute_is_recommended(self):
        for record in self:
            record.is_recommended = (record.rating == "2")

    @api.depends('equipment_id','rating_date')
    def _compute_name(self):
        for record in self:
            record.name = f"{record.equipment_id.name} - {record.rating_date}"