// =============================================================
// AUTO-GENERATED TESTS. DO NOT EDIT MANUALLY.
// Source: spec/todolist.yaml
// Generator: gen_tests.py v1.0
// =============================================================
using System;
using System.Collections.Generic;
using NUnit.Framework;
using Lab.Interfaces;

namespace Module.Tests
{
    [TestFixture]
    public class ToDoListManagerTests
    {
        private IToDoListManager _sut;

        [SetUp]
        public void SetUp()
        {
            _sut = new ToDoListManager(); 
        }


        [Test]
        [Description("Klass: Valid description")]
        [TestCase("Buy milk")]
        public void Test_AddTask_Valid_description(string input)
        {
            // === Act ===
            _sut.AddTask(input);

            // === Assert ===
            Assert.Pass();
        }


        [Test]
        [Description("Klass: Empty string")]
        [TestCase("")]
        public void Test_AddTask_Empty_string(string input)
        {
            // === Act ===
            _sut.AddTask(input);

            // === Assert ===
            Assert.Pass();
        }


        [Test]
        [Description("Klass: Empty list")]
        
        public void Test_GetTasks_Empty_list()
        {
            // === Act ===
            var result = _sut.GetTasks();

            // === Assert ===
            Assert.Pass();
        }

    }
}
