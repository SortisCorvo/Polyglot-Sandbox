#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char state[50] = "";   //状态名数组

typedef struct {
    //存储已经出现的键的名字和位置
    char key[100];
    int first_line;
} Seenkey;
Seenkey seen[500];   //最多五百个不同键（五百个结构体变量）
int seenCount = 0;

//去掉行首尾空白函数
void trim (char* str)
{
    //跳过开头空白（找到第一个非空白字符的索引）
    int start = 0;
    while (str[start] == ' ' || str[start] == '\t' || str[start] == '\n' || str[start] == '\r') start++;
    if (str[start] == '\0') return;
    //此时str已经去首
    //跳过末尾空白（从后往前找到最后一个非空白字符的索引）
    int end = strlen (str) - 1;   //找到最末尾的字符（减去末尾空字符）
    while (end > 0 && (str[end] == ' ' || str[end] == '\t' || str[end] == '\n' || str[end] == '\r')) {
        //如果是空字符，就往前移一位
        end --;
    }
    if (start > end) {
        //如果整个字符串都是空白
        str[0] = '\0';
        return;
    }
    //将有效部分移动到开头
    for (int i = start; i <= end; i ++) {
        str[i - start] = str[i];
    }
    str[end - start + 1] = '\0';
}

int FindKey (const char* fullkey) 
{
    //查找重复键函数
    for (int i = 0; i < seenCount; i ++) {
        if (strcmp (seen[i].key, fullkey) == 0) return i;   //如果找到重复键，返回索引
    }
    return -1;   //如果没找到重复键
}

int main ()
{
    fprintf(stderr, "Checker started\n");

    state[0] = '\0';   //初始为无状态

    char line[256] = {0};   //存储一次读取的行
    int len = 0;

    int line_num = 1;

    //从标准输入流逐行读取
    while (fgets (line, sizeof (line), stdin) != NULL) {
        line_num ++;
        //读取一行之后
        fprintf(stderr, "Processing line %d: %s\n", line_num, line);

        line[strcspn (line, "\n")] = '\0';   //把第一个换行符替换成空字符
        if (line[0] == '\0' || line[0] == '#') continue;   //跳过空行和注释

        trim (line);   //去掉首尾的空白
        if (line[0] == '\0') continue;

        if (line[0] == '}') {
            //遇到“}”，分组结束
            state[0] = '\0';
            continue;
        }

        //分组开始
        char* brace = strchr (line, '{');
        if (brace != NULL) {
            *brace = '\0';   //在“{”处切断字符串
            trim (line);   //利用这个函数去掉首尾空白，现在line是分组名
            strcpy (state, line);
            continue;
        }

        //处理键值对
        char* eq = strchr (line, '=');   //遇到“=”之后
        if (eq != NULL) {   //确保遇到了“=”
            *eq = '\0';   //用空字符分割键和值
            char* key = line;   //指向键值第一个字符的指针
            char* value = eq + 1;
            trim (key);
            trim (value);

            //构造完整的键名
            char fullkey[100];
            if (state[0] != '\0') {
                //当处在分组中时，加上分组名
                sprintf (fullkey, "%s::%s", state, key);   //将内容以“分组名::键”的形式写入fullkey
            } else {
                strcpy (fullkey, key);   //否则直接将键写入fullkey
            }

            int idx = FindKey (fullkey);
            if (idx != -1) {
                //如果是重复键，输出错误信息
                printf ("%d|重复键 '%s'\n", line_num, fullkey);
            } else {
                //第一次出现，存储
                strcpy (seen[seenCount].key, fullkey);
                seen[seenCount].first_line = line_num;
                seenCount ++;
            }
        }
    }
    fprintf(stderr, "Checker finished\n");
}


//制作于2026年6月14日