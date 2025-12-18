# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_recursive.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: salamoun <salamoun@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2025/12/19 00:31:46 by slaaouin          #+#    #+#              #
#    Updated: 2025/12/19 00:32:20 by salamoun         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #


def ft_count_harvest_recursive():
    c = int(input("Days until harvest: "))
    ft_recurse(1, c)
    print("Harvest time!")


def ft_recurse(day, c):
    if day > c:
        return
    print("Day", day)
    ft_recurse(day + 1, c)
