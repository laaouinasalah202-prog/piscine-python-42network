# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_iterative.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: salamoun <salamoun@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2025/12/19 00:31:29 by slaaouin          #+#    #+#              #
#    Updated: 2025/12/19 00:36:09 by salamoun         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_iterative():
    c = int(input("Days until harvest: "))
    i = int(1)
    while i <= c:
        print("Day", i)
        i += 1
    print("Harvest time!")
