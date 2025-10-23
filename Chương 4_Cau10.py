# Câu 10: Vẽ hình dùng Sleep
import time
import os

shapes = [
    """
    *
   * *
  *****
 *     *
*       *
    """,

    """
    *****
   *     *
  *       *
   *     *
    *****
    """,

    """
     *
    ***
   *****
    ***
     *
    """,

    """
    *   *
     * *
      *
     * *
    *   *
    """
]


for shape in shapes:
    os.system("cls" if os.name == "nt" else "clear")  # Xóa màn hình
    print(shape)
    time.sleep(5)