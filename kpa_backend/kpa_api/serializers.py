from rest_framework import serializers
from .models import WheelSpecification

class WheelSpecificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = WheelSpecification
        fields = '__all__'

    def validate(self, data):
        # Roller Bearing Outer Dia
        outer_dia = data.get('roller_bearing_outer_dia', '').strip()
        custom_outer_dia = data.get('custom_roller_bearing_outer_dia', '').strip()
        #if outer_dia's value is Other and custom_outer_dia is empty, raise validation error
        if outer_dia == 'Other' and not custom_outer_dia:
            raise serializers.ValidationError({
                'custom_roller_bearing_outer_dia': "Custom value is required when 'Other' is selected for Roller Bearing Outer Dia."
            })

        # Roller Bearing Bore Dia
        bore_dia = data.get('roller_bearing_bore_dia', '').strip()
        custom_bore_dia = data.get('custom_roller_bearing_bore_dia', '').strip()
        if bore_dia == 'Other' and not custom_bore_dia:
            raise serializers.ValidationError({
                'custom_roller_bearing_bore_dia': "Custom value is required when 'Other' is selected for Roller Bearing Bore Dia."
            })

        # Roller Bearing Width
        width = data.get('roller_bearing_width', '').strip()
        custom_width = data.get('custom_roller_bearing_width', '').strip()
        if width == 'Other' and not custom_width:
            raise serializers.ValidationError({
                'custom_roller_bearing_width': "Custom value is required when 'Other' is selected for Roller Bearing Width."
            })

        # Axle Box Housing Bore Dia
        axle_bore = data.get('axle_box_housing_bore_dia', '').strip()
        custom_axle_bore = data.get('custom_axle_box_housing_bore_dia', '').strip()
        if axle_bore == 'Other' and not custom_axle_bore:
            raise serializers.ValidationError({
                'custom_axle_box_housing_bore_dia': "Custom value is required when 'Other' is selected for Axle Box Housing Bore Dia."
            })

        # Wheel Disc Width
        wheel_width = data.get('wheel_disc_width', '').strip()
        custom_wheel_width = data.get('custom_wheel_disc_width', '').strip()
        if wheel_width == 'Other' and not custom_wheel_width:
            raise serializers.ValidationError({
                'custom_wheel_disc_width': "Custom value is required when 'Other' is selected for Wheel Disc Width."
            })

        return data
