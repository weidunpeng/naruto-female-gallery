#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
火影忍者图库部署检查脚本
用于检查GitHub Pages部署状态
"""

import requests
import time
import sys

def check_github_user(username):
    """检查GitHub用户是否存在"""
    print(f"🔍 检查GitHub用户: {username}")
    
    url = f"https://api.github.com/users/{username}"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            user_data = response.json()
            print(f"✅ 用户存在: {user_data.get('name', username)}")
            print(f"   仓库数: {user_data.get('public_repos', '未知')}")
            print(f"   粉丝数: {user_data.get('followers', '未知')}")
            return True
        else:
            print(f"❌ 用户不存在或无法访问: {username}")
            return False
    except Exception as e:
        print(f"⚠️ 检查用户时出错: {e}")
        return None

def check_repository(username, repo_name):
    """检查仓库是否存在"""
    print(f"\n🔍 检查仓库: {username}/{repo_name}")
    
    url = f"https://api.github.com/repos/{username}/{repo_name}"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            repo_data = response.json()
            print(f"✅ 仓库存在: {repo_data.get('full_name')}")
            print(f"   描述: {repo_data.get('description', '无描述')}")
            print(f"   星标: {repo_data.get('stargazers_count', 0)}")
            print(f"   最后更新: {repo_data.get('updated_at', '未知')}")
            return True
        elif response.status_code == 404:
            print(f"❌ 仓库不存在: {repo_name}")
            print("   请创建仓库: naruto-female-gallery")
            return False
        else:
            print(f"⚠️ 检查仓库时出错: {response.status_code}")
            return None
    except Exception as e:
        print(f"⚠️ 检查仓库时出错: {e}")
        return None

def check_github_pages(username, repo_name):
    """检查GitHub Pages状态"""
    print(f"\n🔍 检查GitHub Pages: {username}.github.io/{repo_name}/")
    
    # 检查仓库的Pages设置
    url = f"https://api.github.com/repos/{username}/{repo_name}/pages"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            pages_data = response.json()
            print(f"✅ GitHub Pages已启用")
            print(f"   状态: {pages_data.get('status', '未知')}")
            print(f"   URL: {pages_data.get('html_url', '未知')}")
            print(f"   源分支: {pages_data.get('source', {}).get('branch', '未知')}")
            return True
        elif response.status_code == 404:
            print(f"❌ GitHub Pages未启用")
            print("   请到仓库设置 → Pages → 启用")
            return False
        else:
            print(f"⚠️ 检查Pages时出错: {response.status_code}")
            return None
    except Exception as e:
        print(f"⚠️ 检查Pages时出错: {e}")
        return None

def check_website_access(username, repo_name):
    """检查网站是否可以访问"""
    website_url = f"https://{username}.github.io/{repo_name}/"
    print(f"\n🌐 检查网站访问: {website_url}")
    
    try:
        response = requests.get(website_url, timeout=15)
        if response.status_code == 200:
            print(f"✅ 网站可正常访问!")
            print(f"   状态码: {response.status_code}")
            print(f"   内容类型: {response.headers.get('content-type', '未知')}")
            
            # 检查是否包含火影忍者关键词
            content = response.text.lower()
            keywords = ['火影', 'naruto', 'sakura', 'hinata']
            found_keywords = [kw for kw in keywords if kw in content]
            
            if found_keywords:
                print(f"   检测到关键词: {', '.join(found_keywords)}")
            else:
                print(f"   警告: 未检测到火影忍者相关内容")
                
            return True
        elif response.status_code == 404:
            print(f"❌ 网站返回404错误")
            print("   可能原因:")
            print("   1. GitHub Pages未启用")
            print("   2. 文件未上传或文件名错误")
            print("   3. 部署尚未完成（等待几分钟）")
            return False
        else:
            print(f"⚠️ 网站访问异常: {response.status_code}")
            return False
    except requests.exceptions.Timeout:
        print(f"⚠️ 访问超时，请稍后重试")
        return False
    except Exception as e:
        print(f"⚠️ 访问网站时出错: {e}")
        return False

def generate_deployment_guide(username):
    """生成部署指南"""
    print(f"\n📋 专属部署指南 for {username}")
    print("=" * 50)
    
    print(f"\n1. 创建GitHub仓库")
    print(f"   仓库名: naruto-female-gallery")
    print(f"   描述: 火影忍者女性角色精美图片图库")
    print(f"   权限: Public")
    print(f"   不要勾选 'Add a README file'")
    
    print(f"\n2. 上传文件")
    print(f"   上传以下文件到仓库根目录:")
    print(f"   - index.html (主网站文件)")
    print(f"   - README.md (说明文档)")
    print(f"   提交信息: '初始提交：火影忍者女性角色图库'")
    
    print(f"\n3. 启用GitHub Pages")
    print(f"   仓库设置 → Pages → Source")
    print(f"   分支: main")
    print(f"   文件夹: / (root)")
    print(f"   点击 Save")
    
    print(f"\n4. 访问网站")
    print(f"   网址: https://{username}.github.io/naruto-female-gallery/")
    print(f"   等待1-2分钟部署完成")
    
    print(f"\n5. 验证部署")
    print(f"   运行此脚本检查: python check_deployment.py")
    
    print("\n" + "=" * 50)

def main():
    """主函数"""
    print("=" * 50)
    print("火影忍者女性角色图库 - 部署检查工具")
    print("=" * 50)
    
    # 配置信息
    username = "weidunpeng"
    repo_name = "naruto-female-gallery"
    website_url = f"https://{username}.github.io/{repo_name}/"
    
    print(f"\n📊 部署信息:")
    print(f"   GitHub用户: {username}")
    print(f"   仓库名称: {repo_name}")
    print(f"   网站地址: {website_url}")
    print(f"   检查时间: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # 执行检查
    print(f"\n🔧 开始检查部署状态...")
    
    results = {
        "用户检查": check_github_user(username),
        "仓库检查": check_repository(username, repo_name),
        "Pages检查": check_github_pages(username, repo_name),
        "网站访问": check_website_access(username, repo_name)
    }
    
    # 总结
    print(f"\n📈 检查结果总结:")
    print("-" * 30)
    
    success_count = sum(1 for result in results.values() if result is True)
    total_count = len(results)
    
    for check_name, result in results.items():
        status = "✅ 通过" if result is True else "❌ 失败" if result is False else "⚠️ 未知"
        print(f"{check_name}: {status}")
    
    print(f"-" * 30)
    print(f"通过率: {success_count}/{total_count}")
    
    if success_count == total_count:
        print(f"\n🎉 恭喜！部署已完成且一切正常！")
        print(f"你的网站已上线: {website_url}")
        print(f"可以分享给朋友访问了！")
    elif success_count == 0:
        print(f"\n🚨 尚未开始部署！")
        generate_deployment_guide(username)
    else:
        print(f"\n⚠️ 部分检查未通过，请根据提示解决问题")
        generate_deployment_guide(username)
    
    print(f"\n💡 下一步建议:")
    if results["网站访问"] is True:
        print("1. 分享网站链接给朋友")
        print("2. 考虑添加更多角色或图片")
        print("3. 优化SEO和社交媒体分享")
    else:
        print("1. 按照上方指南完成部署")
        print("2. 上传 index.html 文件到GitHub")
        print("3. 启用GitHub Pages")
        print("4. 等待几分钟后重新检查")
    
    print(f"\n🛠️ 已准备的文件:")
    print("1. deploy_package/index.html - 主网站文件（已重命名）")
    print("2. deploy_package/README.md - 项目说明")
    print("3. deploy_package/check_deployment.py - 本检查脚本")
    
    print(f"\n" + "=" * 50)
    print("检查完成！")
    print("=" * 50)

if __name__ == "__main__":
    main()