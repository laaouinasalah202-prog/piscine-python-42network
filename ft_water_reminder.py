# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_water_reminder.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: salamoun <salamoun@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2025/12/19 00:34:40 by slaaouin          #+#    #+#              #
#    Updated: 2025/12/19 00:35:23 by salamoun         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_water_reminder():
    x = int(input("Days since last watering: "))
    if x > 2:
        print("Water the plants!")
    else:
        print("plants are fine")
