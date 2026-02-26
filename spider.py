import requests

def get_data(url):
    """获取网页数据"""
    try:
        resp = requests.get(url, timeout=10)
        return resp.text
    except:
        return "获取失败"

# 示例
if __name__ == "__main__":
    result = get_data("https://www.baidu.com")
    print(f"获取到 {len(result)} 个字符")
