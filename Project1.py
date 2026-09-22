length = float(input("What is the length of the fence?  "))
width = float(input("What is the width of the fence?  "))
board_length = float(input("What is the length of the boards?"))
post_distance = float(input("What is the distance in between the posts?  "))

if length % post_distance != 0 or width % post_distance != 0:
    print("Length and width must be divisible by post distance")

elif board_length < post_distance:
    print("Board length can't be less than post distance")

else:
    num_posts = 2 * (length / post_distance + width / post_distance)
    boards_per_post = int(input("How many boards do you want per post?  "))
    perimeter = 2 * (length + width)
    boards_per_row = perimeter / board_length
    total_boards = boards_per_row * boards_per_post
    price_per_post = float(input("What is the price per post?  "))
    total_post_cost = price_per_post * num_posts
    price_per_board = float(input("How much does each board cost?  "))
    total_board_cost = price_per_board * total_boards
    total = total_post_cost + total_board_cost

    print(f"Total number of posts: {num_posts}")
    print(f"Total number of boards: {total_boards}")
    print(f"Total cost of posts: ${total_post_cost}")
    print(f"Total cost of boards: ${total_board_cost}")
    print(f"Total cost: {total}")