#ifdef _WIN32
    #define EXPORT __declspec(dllexport)
#else
    #define EXPORT
#endif

#define black_player 'X'
#define white_player 'O'

static char board [3][3] = {0};
static int cell = 0;

EXPORT void clear_board (void) //初始化棋盘
{
    int a = 0,b = 0;
    while (a < 3) {
        for (b = 0; b < 3; b ++) {
            board [a][b] = ' ';
        }
        a ++;
    }
    cell = 0;
}

EXPORT int inrule (int x, int y) //判断落子是否合法
{
    if (x < 0 || x > 2) return 0; //判断X坐标是否合法
    if (y < 0 || y > 2) return 0; //判断Y坐标是否合法

    if (board [x][y] != ' ') {
        return 0;
    }else return 1;
}

EXPORT void move (int x, int y, char player) //落子
{
    if (player == 'X') {
        board [x][y] = 'X';
    }else if (player == 'O') {
        board [x][y] = 'O';
    }
    cell ++;
}

EXPORT char winner (int x, int y, char player) //判断胜者
{
    int j, i;

    //检查每一行
    j = 0;
    for (i = 0; i < 3; i ++) { 
        if (board [i][y] == player) j ++;
    }
    if (j == 3) return player;

    //检查每一列
    j = 0;
    for (i = 0; i < 3; i ++) {
        if (board [x][i] == player) j ++;
    }
    if (j == 3) return player;

    //检查对角线一（左上到右下）
    if (x == y) {
        j = 0;
        for (i = 0; i < 3; i ++) {
            if (board [i][i] == player) j ++;
        }
        if (j == 3) return player;
    }

    //检查对角线二（右上到左下）
    if (x + y == 2) {
        j = 0;
        for (int i = 0; i < 3; i ++) {
            if (board [i][2 - i] == player) j ++;
        }
        if (j == 3) return player;
    }

    return ' ';
}

EXPORT int isfull (void) //判断棋盘是否已满
{
    if (cell == 9) return 1;
    if (cell != 9) return 0;
}

EXPORT char getcell (int x, int y) //获得指定棋子
{
    if (x < 0 || x > 2) return '?';
    if (y < 0 || y > 2) return '?';

    return board [x][y];
}

//开始制作时间2026.2.28 21:00