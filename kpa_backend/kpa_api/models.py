from django.db import models

class WheelSpecification(models.Model):
    # Standard measurement fields (formatted strings)
    tread_diameter_new = models.CharField(max_length=50)
    last_shop_issue_size_dia = models.CharField(max_length=50)
    condemning_dia = models.CharField(max_length=50)
    wheel_gauge_ifd = models.CharField(max_length=50)

    # Permissible Variation fields 
    permissible_variation_same_axle = models.CharField()
    permissible_variation_same_bogie = models.CharField()
    permissible_variation_same_coach = models.CharField()

    # Profile-related specs
    wheel_profile_rdso_91146_alt2 = models.CharField(max_length=50)
    intermediate_wwp_rdso_92082 = models.CharField(max_length=50)
    bearing_seat_diameter = models.CharField(max_length=50)

    # Dropdown fields + optional custom overrides
    roller_bearing_outer_dia = models.CharField(max_length=50)
    custom_roller_bearing_outer_dia = models.CharField(max_length=50, null=True, blank=True)

    roller_bearing_bore_dia = models.CharField(max_length=50)
    custom_roller_bearing_bore_dia = models.CharField(max_length=50, null=True, blank=True)

    roller_bearing_width = models.CharField(max_length=50)
    custom_roller_bearing_width = models.CharField(max_length=50, null=True, blank=True)

    axle_box_housing_bore_dia = models.CharField(max_length=50)
    custom_axle_box_housing_bore_dia = models.CharField(max_length=50, null=True, blank=True)

    wheel_disc_width = models.CharField(max_length=50)
    custom_wheel_disc_width = models.CharField(max_length=50, null=True, blank=True)

    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"WheelSpec #{self.id} - Gauge: {self.wheel_gauge_ifd}"
