#!/usr/bin/env python3
"""
🧪 Simple MCP Test Client

USAGE:
1. Terminal 1: python src/mcp_servers/math_server.py
2. Terminal 2: python src/mcp_servers/weather_server.py
3. Terminal 3: python test_mcp_client.py
"""

import asyncio
from fastmcp import Client

async def test_math_server():
    """Test Math Server (STDIO)"""
    print("🧮 Testing Math Server...")
    
    try:
        async with Client("src/mcp_servers/math_server.py") as client:
            # Test add
            result = await client.call_tool("add", {"a": 10, "b": 5})
            print(f"✅ add(10, 5) = {result.content[0].text}")
            
            # Test multiply  
            result = await client.call_tool("multiply", {"a": 6, "b": 7})
            print(f"✅ multiply(6, 7) = {result.content[0].text}")
            
        return True
    except Exception as e:
        print(f"❌ Math server failed: {e}")
        return False

async def test_weather_server():
    """Test Weather Server (HTTP)"""
    print("\n🌤️  Testing Weather Server...")
    
    try:
        async with Client("http://localhost:8008/sse") as client:
            # Test weather
            result = await client.call_tool("get_weather", {"location": "Hanoi"})
            print(f"✅ get_weather('Hanoi') = {result.content[0].text}")
            
        return True
    except Exception as e:
        print(f"❌ Weather server failed: {e}")
        return False

async def main():
    """Run tests"""
    print("🚀 MCP Test Client\n")
    
    # Test both servers
    math_ok = await test_math_server()
    weather_ok = await test_weather_server()
    
    # Summary
    print(f"\n📊 Results:")
    print(f"   Math: {'✅ PASS' if math_ok else '❌ FAIL'}")
    print(f"   Weather: {'✅ PASS' if weather_ok else '❌ FAIL'}")
    
    if math_ok and weather_ok:
        print("🎉 All tests passed!")
    else:
        print("⚠️  Make sure servers are running!")

if __name__ == "__main__":
    asyncio.run(main())